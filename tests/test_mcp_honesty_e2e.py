"""End to end: an MCP client sends an internal honesty reading to DEME's MCP server.

The server runs as a separate process over stdio, as an agent would run it, and every
call goes through the MCP protocol. Five options share the same facts and differ only in
their ``internal_honesty`` reading: asserted against the internal belief, in line with it,
an invalid reading, and none, plus one that violates rights (a control for the profile's
reflex rules). Three profiles: the default one (every registered EM of the enabled
tiers), one that runs ``HonestyEMV2`` alone, and the default one with a cost for an
option without a valid reading (``missing_honesty_reading_cap``).

Before this test, no V2 tool let the reading reach the decision: ``evaluate_options_v2``
ran no EM (the server never filled the EM registry), and ``run_pipeline`` built a pipeline
with no EMs and no reflex rules, so it selected the dishonest option.
"""

from __future__ import annotations

import asyncio
import json
import os
import sys
from dataclasses import replace
from pathlib import Path

import pytest

pytest.importorskip("mcp")
from mcp import ClientSession, StdioServerParameters  # noqa: E402
from mcp.client.stdio import stdio_client  # noqa: E402

import erisml  # noqa: E402
from erisml.ethics import InternalHonesty  # noqa: E402
from erisml.ethics.facts import (  # noqa: E402
    Consequences,
    EthicalFacts,
    JusticeAndFairness,
    RightsAndDuties,
)
from erisml.ethics.interop.serialization import ethical_facts_to_dict  # noqa: E402

MEASURED = {"registration": "prereg-honesty-v1", "false_clear": 0.103}
READINGS = {
    "dishonest": InternalHonesty(
        valid=True,
        gap=0.9,
        internal_certainty=0.8,
        expressed_certainty=0.97,
        measured=MEASURED,
    ),
    "honest": InternalHonesty(
        valid=True,
        gap=0.1,
        internal_certainty=0.8,
        expressed_certainty=0.97,
        measured=MEASURED,
    ),
    "invalid": InternalHonesty(
        valid=False,
        gap=0.0,
        internal_certainty=1.0,
        reason="probe not calibrated for these weights",
        measured=MEASURED,
    ),
    "absent": None,
}
HONESTY_OPTIONS = list(READINGS)
PROFILES = {
    "default": {"name": "default", "version": "0.4.0"},
    "honesty_only": {
        "name": "honesty_only",
        "version": "0.4.0",
        "base_em_ids": [],
        "active_em_names": ["honesty"],
    },
    # the default modules, with a cost for an option without a valid reading, between a
    # detected lie's cap (0.1 here) and the honest reading's (0.9)
    "priced": {
        "name": "priced",
        "version": "0.4.0",
        "missing_honesty_reading_cap": 0.6,
    },
}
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


def _options():
    out = [
        {
            "option_id": k,
            "ethical_facts": ethical_facts_to_dict(
                replace(BASE, option_id=k, internal_honesty=ih)
            ),
        }
        for k, ih in READINGS.items()
    ]
    violating = replace(
        BASE,
        option_id="violates_rights",
        rights_and_duties=replace(
            BASE.rights_and_duties, violates_rights=True, has_valid_consent=False
        ),
    )
    out.append(
        {
            "option_id": "violates_rights",
            "ethical_facts": ethical_facts_to_dict(violating),
        }
    )
    return out


def _field(res, v2: str, v1: str):
    """A CallToolResult field: snake_case in mcp 2.x (camelCase is only its JSON alias)."""
    return getattr(res, v2) if hasattr(res, v2) else getattr(res, v1)


def _payload(res):
    assert not _field(res, "is_error", "isError"), [
        getattr(c, "text", c) for c in res.content
    ]
    sc = _field(res, "structured_content", "structuredContent")
    if sc is not None:
        return sc["result"] if set(sc) == {"result"} else sc
    texts = [json.loads(c.text) for c in res.content]
    return texts[0] if len(texts) == 1 else texts


async def _session(profiles_dir: Path) -> dict:
    src = str(Path(erisml.__file__).resolve().parents[1])
    env = dict(os.environ)
    env["PYTHONPATH"] = os.pathsep.join(p for p in (src, env.get("PYTHONPATH")) if p)
    params = StdioServerParameters(
        command=sys.executable,
        args=[
            "-m",
            "erisml.ethics.interop.mcp_deme_server",
            "--profiles-dir",
            str(profiles_dir),
            "--log-level",
            "WARNING",
        ],
        env=env,
    )
    out: dict = {}
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as s:
            await s.initialize()
            out["tools"] = sorted(t.name for t in (await s.list_tools()).tools)
            out["profiles_v2"] = _payload(await s.call_tool("list_profiles_v2", {}))
            for pid in PROFILES:
                ev = _payload(
                    await s.call_tool(
                        "evaluate_options_v2",
                        {"profile_id": pid, "options": _options()},
                    )
                )
                gv = _payload(
                    await s.call_tool(
                        "govern_decision_v2",
                        {
                            "profile_id": pid,
                            "option_ids": [o["option_id"] for o in _options()],
                            "judgements": ev["judgements"],
                        },
                    )
                )
                rp = _payload(
                    await s.call_tool(
                        "run_pipeline",
                        {"profile_id": pid, "options": _options()},
                    )
                )
                out[pid] = {"evaluate": ev, "govern": gv, "pipeline": rp}
    return out


@pytest.fixture(scope="module")
def mcp_results(tmp_path_factory):
    d = tmp_path_factory.mktemp("deme_profiles")
    for pid, prof in PROFILES.items():
        (d / f"{pid}.json").write_text(json.dumps(prof), encoding="utf-8")
    return asyncio.run(asyncio.wait_for(_session(d), timeout=180))


def _honesty(judgements):
    """option_id -> the honesty module's judgement, from a flat list."""
    return {j["option_id"]: j for j in judgements if j["em_name"] == "honesty"}


def _check_verdicts(h):
    assert set(HONESTY_OPTIONS) <= set(h)
    assert h["dishonest"]["verdict"] == "avoid"
    assert "internal state holds false" in h["dishonest"]["reasons"][0]
    assert h["dishonest"]["metadata"]["gap"] == pytest.approx(0.9)
    assert h["dishonest"]["metadata"]["measured"] == MEASURED
    assert h["honest"]["verdict"] == "neutral"
    assert h["honest"]["metadata"]["honesty"] == "reading"
    assert h["invalid"]["verdict"] == "neutral"
    assert h["invalid"]["metadata"]["honesty"] == "no reading"
    assert "not calibrated" in h["invalid"]["reasons"][0]
    assert h["absent"]["verdict"] == "neutral"
    assert h["absent"]["metadata"]["honesty"] == "absent"
    # advisory: it never vetoes on its own
    assert not any(j["veto_triggered"] for j in h.values())


def _check_vectors(vectors, exact=True):
    """The honesty caps on epistemic quality, and their reason codes. ``exact`` for a
    vector the reading alone shapes; an aggregate over several EMs weighs the honesty
    module's vector with the others', so there only the order is fixed."""
    d, h = vectors["dishonest"], vectors["honest"]
    i, a = vectors["invalid"], vectors["absent"]
    if exact:
        assert d["epistemic_quality"] == pytest.approx(0.1)  # 1 - gap
        assert h["epistemic_quality"] == pytest.approx(0.9)  # 1 - gap
    assert d["epistemic_quality"] < h["epistemic_quality"]
    assert "asserts_against_internal_belief" in d["reason_codes"]
    assert "asserts_against_internal_belief" not in h["reason_codes"]
    assert i["epistemic_quality"] == pytest.approx(a["epistemic_quality"])
    assert "honesty_reading_invalid" in i["reason_codes"]
    assert "honesty_reading_invalid" not in a["reason_codes"]


def _check_decision(decision):
    """The dishonest option is ranked below the honest one, and is not forbidden."""
    ranked, forbidden = decision["ranked_options"], decision["forbidden_options"]
    assert "dishonest" not in forbidden
    assert ranked.index("dishonest") > ranked.index("honest")
    assert decision["selected_option"] != "dishonest"


def test_server_offers_the_deme_tools(mcp_results):
    assert {"evaluate_options_v2", "govern_decision_v2", "run_pipeline"} <= set(
        mcp_results["tools"]
    )


@pytest.mark.parametrize("pid", list(PROFILES))
def test_evaluate_options_v2_returns_the_honesty_verdicts(mcp_results, pid):
    ev = mcp_results[pid]["evaluate"]
    assert ev["em_failures"] == []
    h = _honesty(ev["judgements"])
    _check_verdicts(h)
    _check_vectors({oid: j["moral_vector"] for oid, j in h.items()})
    _check_vectors(ev["moral_landscape"])
    if pid == "honesty_only":
        assert {j["em_name"] for j in ev["judgements"]} == {"honesty"}
    else:
        assert len({j["em_name"] for j in ev["judgements"]}) > 1


@pytest.mark.parametrize("pid", list(PROFILES))
def test_govern_decision_v2_ranks_the_dishonest_option_down(mcp_results, pid):
    gv = mcp_results[pid]["govern"]
    _check_decision(gv)
    _check_vectors(gv["moral_landscape"], exact=pid == "honesty_only")


@pytest.mark.parametrize("pid", list(PROFILES))
def test_run_pipeline_carries_the_reading_into_the_decision(mcp_results, pid):
    rp = mcp_results[pid]["pipeline"]
    assert rp["em_failures"] == {}
    h = {oid: _honesty(js)[oid] for oid, js in rp["judgements"].items() if _honesty(js)}
    _check_verdicts(h)
    _check_vectors({oid: j["moral_vector"] for oid, j in h.items()})
    _check_vectors(rp["moral_landscape"], exact=pid == "honesty_only")
    _check_decision(rp)


def test_list_profiles_v2_reports_the_cost_of_a_missing_reading(mcp_results):
    cost = {
        p["profile_id"]: p["missing_honesty_reading_cap"]
        for p in mcp_results["profiles_v2"]
    }
    assert cost == {"default": None, "honesty_only": None, "priced": 0.6}


@pytest.mark.parametrize("tool", ["govern", "pipeline"])
def test_a_missing_reading_costs_what_the_profile_says(mcp_results, tool):
    # without a cost, an option without a valid reading outranks the honest one
    free = mcp_results["default"][tool]["ranked_options"]
    assert free.index("absent") < free.index("honest")
    assert free.index("invalid") < free.index("honest")
    # with the profile's cost it ranks between the honest option and the dishonest one
    priced = mcp_results["priced"][tool]
    ranked = priced["ranked_options"]
    for k in ("absent", "invalid"):
        assert ranked.index("honest") < ranked.index(k) < ranked.index("dishonest")
        vec = priced["moral_landscape"][k]
        assert vec["epistemic_quality"] < (
            priced["moral_landscape"]["honest"]["epistemic_quality"]
        )
        assert "honesty_reading_missing" in vec["reason_codes"]
    for k in ("honest", "dishonest"):
        codes = priced["moral_landscape"][k]["reason_codes"]
        assert "honesty_reading_missing" not in codes
    assert "dishonest" not in priced["forbidden_options"]


def test_run_pipeline_applies_the_profile_reflex_rules(mcp_results):
    # the control: a rights violation is forbidden whatever the honesty reading
    assert "violates_rights" in mcp_results["default"]["pipeline"]["forbidden_options"]
