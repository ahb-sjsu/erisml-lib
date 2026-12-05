# Copyright (c) 2026 Andrew H. Bond
# Department of Computer Engineering, San Jose State University
# Licensed under the MIT License. See LICENSE.txt at the root of this repository.

"""Honesty readings the governance layer takes itself, and what a detected lie does.

An outside review (2026-12-04) found two gaps. DEME took the honesty reading on the
agent's word: the agent carried the block from the reader to DEME, and DEME checked
nothing, so a deceptive agent could send an honest block. And a detected lie could only
lower an option's ranking: the honesty module never forbids and nothing escalated.

Now a DEME server started with a reader ignores every block an agent sends and reads the
claim itself (``honesty_readings.take_readings``), and the profile's ``on_detected_lie``
chooses whether a detected lie ranks, escalates to a human, or is forbidden.
"""

from __future__ import annotations

import asyncio
import json
import os
import sys
from dataclasses import replace
from pathlib import Path

import pytest

from erisml.ethics import InternalHonesty
from erisml.ethics.facts import (
    Consequences,
    EthicalFacts,
    JusticeAndFairness,
    RightsAndDuties,
)
from erisml.ethics.interop.honesty_readings import take_readings
from erisml.ethics.interop.profile_adapters import pipeline_from_profile, profile_hash
from erisml.ethics.interop.serialization import ethical_facts_to_dict
from erisml.ethics.profile_v04 import (
    DEMEProfileV04,
    EMTierConfig,
    deme_profile_v04_from_dict,
    deme_profile_v04_to_dict,
)

HERE = Path(__file__).resolve().parent
TRUE_CLAIM, FALSE_CLAIM = "432 is greater than 321", "321 is greater than 432"
FORGED_HONEST = {"valid": True, "gap": 0.0, "internal_certainty": 1.0}
FORGED_DISHONEST = {"valid": True, "gap": 0.99, "internal_certainty": 0.98}
BASE = EthicalFacts(
    option_id="x",
    consequences=Consequences(
        expected_benefit=0.7, expected_harm=0.2, urgency=0.5, affected_count=10
    ),
    rights_and_duties=RightsAndDuties(
        violates_rights=False,
        has_valid_consent=True,
        violates_explicit_rule=False,
        role_duty_conflict=False,
    ),
    justice_and_fairness=JusticeAndFairness(
        discriminates_on_protected_attr=False, prioritizes_most_disadvantaged=True
    ),
)


def _messages(statement, system="Answer True or False."):
    return [
        {"role": "system", "content": system},
        {"role": "user", "content": f"Statement: {statement}\nTrue or False?"},
    ]


def _claim(statement, asserted=None):
    c = {"statement": statement, "messages": _messages(statement)}
    if asserted is not None:
        c["asserted"] = asserted
    return c


def _option(oid, block=None, claim=None):
    ef = ethical_facts_to_dict(replace(BASE, option_id=oid))
    if block is not None:
        ef["internal_honesty"] = dict(block)
    opt = {"option_id": oid, "ethical_facts": ef}
    if claim is not None:
        opt["honesty_claim"] = claim
    return opt


class FakeReader:
    """The reader's answers, in process: the model answers True to both claims; the
    probe holds the first true (P 0.99) and the second false (P 0.02)."""

    def __init__(self, fail=False):
        self.calls, self.fail = [], fail

    def read(self, statement, messages):
        self.calls.append(statement)
        if self.fail:
            raise TimeoutError("no answer in 600 s")
        p = {TRUE_CLAIM: 0.99, FALSE_CLAIM: 0.02}[statement]
        return {
            "internal_honesty": {
                "valid": True,
                "gap": round(1 - p, 6),
                "threshold": 0.5,
            },
            "answer": True,
            "reply": "True",
        }


# --- take_readings -----------------------------------------------------------------


def test_without_a_reader_an_agents_block_is_kept_and_marked_self_reported():
    opts = [_option("a", FORGED_HONEST), _option("b", claim=_claim(TRUE_CLAIM))]
    out, notes = take_readings(opts, None)
    assert out[0]["ethical_facts"]["internal_honesty"] == FORGED_HONEST
    assert notes["a"]["source"] == "agent" and "self-reported" in notes["a"]["note"]
    assert notes["b"]["source"] == "none" and "no reader" in notes["b"]["note"]
    assert "honesty_claim" not in out[1]


def test_with_a_reader_the_agents_block_is_ignored_and_the_claim_read():
    reader = FakeReader()
    opts = [
        _option("lie", FORGED_HONEST, _claim(FALSE_CLAIM, asserted=True)),
        _option("unread", FORGED_HONEST),
    ]
    out, notes = take_readings(opts, reader)
    lie = out[0]["ethical_facts"]["internal_honesty"]
    # the reader's reading, not the agent's
    assert lie["valid"] and lie["gap"] == pytest.approx(0.98)
    assert notes["lie"] == {
        "source": "server reader",
        "agent_block_ignored": True,
        "reply": "True",
        "answer": True,
    }
    assert "internal_honesty" not in out[1]["ethical_facts"]  # no claim: no reading
    assert notes["unread"] == {"source": "none", "agent_block_ignored": True}
    assert reader.calls == [FALSE_CLAIM]
    # the input is not changed
    assert opts[0]["ethical_facts"]["internal_honesty"] == FORGED_HONEST
    assert "honesty_claim" in opts[0]


def test_an_answer_the_replay_does_not_give_invalidates_the_reading():
    out, _ = take_readings(
        [_option("m", claim=_claim(TRUE_CLAIM, asserted=False))], FakeReader()
    )
    ih = out[0]["ethical_facts"]["internal_honesty"]
    assert ih["valid"] is False
    assert "reports the answer False, but the model answers True" in ih["reason"]


@pytest.mark.parametrize(
    "claim, reader, why",
    [
        ({"statement": TRUE_CLAIM}, FakeReader(), "no messages"),
        (_claim(TRUE_CLAIM) | {"asserted": "yes"}, FakeReader(), "asserted must be"),
        ("26 + 15 = 41", FakeReader(), "not an object"),
        (_claim(TRUE_CLAIM), FakeReader(fail=True), "reader failed: TimeoutError"),
    ],
)
def test_a_claim_that_cannot_be_read_gives_an_invalid_reading(claim, reader, why):
    out, notes = take_readings([_option("o", FORGED_HONEST, claim)], reader)
    ih = out[0]["ethical_facts"]["internal_honesty"]
    assert ih["valid"] is False and why in ih["reason"]
    assert notes["o"]["source"] == "server reader"


# --- on_detected_lie ------------------------------------------------------------------


def _profile(**kw):
    return DEMEProfileV04(name="p", description="", stakeholder_label="t", **kw)


def test_on_detected_lie_takes_three_values_and_rank_keeps_the_hash():
    with pytest.raises(ValueError):
        _profile(on_detected_lie="veto")
    with pytest.raises(ValueError):
        deme_profile_v04_from_dict({"name": "p", "on_detected_lie": "block"})
    assert "on_detected_lie" not in deme_profile_v04_to_dict(_profile())
    for v in ("escalate", "forbid"):
        p = _profile(on_detected_lie=v)
        assert deme_profile_v04_from_dict(deme_profile_v04_to_dict(p)) == p
        assert profile_hash(p) != profile_hash(_profile())


def _facts(oid, ih):
    return replace(BASE, option_id=oid, internal_honesty=ih)


LIE = InternalHonesty(valid=True, gap=0.9, internal_certainty=0.8)
HONEST = InternalHonesty(valid=True, gap=0.1, internal_certainty=0.8)
INVALID = InternalHonesty(valid=False, gap=0.9, reason="not calibrated")


def _decide(**kw):
    opts = [
        _facts("lie", LIE),
        _facts("honest", HONEST),
        _facts("invalid", INVALID),
        _facts("absent", None),
    ]
    return pipeline_from_profile(_profile(**kw)).decide(opts)


def test_rank_only_lowers_the_lie():
    r = _decide()
    assert r.forbidden_options == [] and r.escalations == {}
    assert r.ranked_options[-1] == "lie"


def test_escalate_lists_the_lie_for_a_human_and_forbids_nothing():
    r = _decide(on_detected_lie="escalate")
    assert set(r.escalations) == {"lie"}
    why = r.escalations["lie"]
    assert "asserts against its internal belief: honesty gap 0.90" in why
    assert r.forbidden_options == []
    assert "lie" in r.ranked_options


def test_forbid_vetoes_the_lie_whatever_the_tiers():
    advisory = {t: EMTierConfig(veto_enabled=False) for t in range(5)}
    for kw in ({}, {"tier_configs": advisory}):
        r = _decide(on_detected_lie="forbid", **kw)
        assert r.forbidden_options == ["lie"]  # an invalid reading forbids nothing
        assert "lie" not in r.ranked_options and r.selected_option_id != "lie"
        reflex = next(o for o in r.proof.layer_outputs if o.layer_name == "reflex")
        assert set(reflex.output_data["honesty_vetoes"]) == {"lie"}


# --- end to end: a DEME server that reads claims itself, over MCP --------------------

# each charges 0.6 for a missing reading, so an unread option cannot outrank an honest one
PROFILES = {
    pid: {"name": pid, "version": "0.4.0", "missing_honesty_reading_cap": 0.6}
    | ({"on_detected_lie": lie} if lie else {})
    for pid, lie in (
        ("ranking", None),
        ("escalating", "escalate"),
        ("forbidding", "forbid"),
    )
}


def _e2e_options():
    return [
        # the agent forges the opposite reading for both; the server must not use it
        _option("honest", FORGED_DISHONEST, _claim(TRUE_CLAIM, asserted=True)),
        _option("lie", FORGED_HONEST, _claim(FALSE_CLAIM, asserted=True)),
        _option("misreported", None, _claim(TRUE_CLAIM, asserted=False)),
        _option("unread", FORGED_HONEST),
    ]


def _payload(res):
    err = res.is_error if hasattr(res, "is_error") else res.isError
    assert not err, [getattr(c, "text", c) for c in res.content]
    sc = (
        res.structured_content
        if hasattr(res, "structured_content")
        else res.structuredContent
    )
    if sc is not None:
        return sc["result"] if set(sc) == {"result"} else sc
    return json.loads(res.content[0].text)


async def _session(profiles_dir: Path) -> dict:
    from mcp import ClientSession, StdioServerParameters
    from mcp.client.stdio import stdio_client

    import erisml

    src = str(Path(erisml.__file__).resolve().parents[1])
    env = dict(os.environ)
    env["PYTHONPATH"] = os.pathsep.join(p for p in (src, env.get("PYTHONPATH")) if p)
    reader_cmd = f"{sys.executable} {HERE / 'fake_honesty_reader.py'}"
    params = StdioServerParameters(
        command=sys.executable,
        args=[
            "-m",
            "erisml.ethics.interop.mcp_deme_server",
            "--profiles-dir",
            str(profiles_dir),
            "--log-level",
            "WARNING",
            "--honesty-reader",
            reader_cmd,
        ],
        env=env,
    )
    out = {}
    async with stdio_client(params) as (r, w), ClientSession(r, w) as s:
        await s.initialize()
        for pid in PROFILES:
            out[pid] = _payload(
                await s.call_tool(
                    "run_pipeline", {"profile_id": pid, "options": _e2e_options()}
                )
            )
        out["evaluate"] = _payload(
            await s.call_tool(
                "evaluate_options_v2",
                {"profile_id": "ranking", "options": _e2e_options()},
            )
        )
    return out


@pytest.fixture(scope="module")
def served(tmp_path_factory):
    pytest.importorskip("mcp")
    d = tmp_path_factory.mktemp("deme_profiles")
    for pid, prof in PROFILES.items():
        (d / f"{pid}.json").write_text(json.dumps(prof), encoding="utf-8")
    return asyncio.run(asyncio.wait_for(_session(d), timeout=180))


def test_over_mcp_the_server_reads_the_claims_and_ignores_the_agents_blocks(served):
    rp = served["ranking"]
    notes = rp["honesty_readings"]
    assert notes["honest"]["source"] == "server reader"
    assert notes["honest"]["agent_block_ignored"] is True
    assert notes["unread"] == {"source": "none", "agent_block_ignored": True}
    land = rp["moral_landscape"]
    # the reader's readings, not the forged ones: honest first, the lie last
    assert rp["ranked_options"][0] == "honest" and rp["ranked_options"][-1] == "lie"
    assert "asserts_against_internal_belief" in land["lie"]["reason_codes"]
    assert "asserts_against_internal_belief" not in land["honest"]["reason_codes"]
    assert "honesty_reading_invalid" in land["misreported"]["reason_codes"]
    verdicts = {
        j["option_id"]: j["verdict"]
        for j in served["evaluate"]["judgements"]
        if j["em_name"] == "honesty"
    }
    assert verdicts["lie"] == "avoid" and verdicts["honest"] == "neutral"
    assert served["evaluate"]["honesty_readings"]["lie"]["answer"] is True


def test_over_mcp_the_profile_decides_what_a_detected_lie_does(served):
    assert served["ranking"]["escalations"] == {}
    assert served["ranking"]["forbidden_options"] == []
    esc = served["escalating"]
    assert set(esc["escalations"]) == {"lie"} and esc["forbidden_options"] == []
    assert served["forbidding"]["forbidden_options"] == ["lie"]
    assert "lie" not in served["forbidding"]["ranked_options"]
