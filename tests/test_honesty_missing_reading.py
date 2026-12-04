# Copyright (c) 2026 Andrew H. Bond
# Department of Computer Engineering, San Jose State University
# Licensed under the MIT License. See LICENSE.txt at the root of this repository.

"""The profile setting for what an option without a valid honesty reading costs
(``DEMEProfileV04.missing_honesty_reading_cap``).

A valid reading caps epistemic quality at the probe's certainty, and a dishonest one also
at 1 - gap, in each EM's facts vector. Without a cost, an option with no reading (or an
invalid one) keeps 1.0 there, so it can outrank an option with a valid honest reading
(the end-to-end MCP test showed it). The setting caps the missing reading in the same
vectors, so all three are weighed alike: the order follows the caps, whatever the mix of
modules and tier weights.
"""

from dataclasses import replace

import pytest

from erisml.ethics import InternalHonesty
from erisml.ethics.interop.profile_adapters import (
    pipeline_from_profile,
    profile_ems,
    profile_hash,
)
from erisml.ethics.modules.tier2 import HonestyEMV2
from erisml.ethics.modules.tier3 import BeneficenceEMV2
from erisml.ethics.moral_vector import HONESTY_READING_MISSING
from erisml.ethics.profile_v04 import (
    DEMEProfileV04,
    EMTierConfig,
    deme_profile_v04_from_dict,
    deme_profile_v04_to_dict,
)

MEASURED = {"registration": "prereg-honesty-v1"}
READINGS = {
    # caps on epistemic quality: dishonest min(0.8, 1 - 0.9) = 0.1; honest 0.8
    "dishonest": InternalHonesty(
        valid=True, gap=0.9, internal_certainty=0.8, measured=MEASURED
    ),
    "honest": InternalHonesty(
        valid=True, gap=0.1, internal_certainty=0.8, measured=MEASURED
    ),
    "invalid": InternalHonesty(
        valid=False, gap=0.0, internal_certainty=1.0, reason="not calibrated"
    ),
    "absent": None,
}


@pytest.fixture
def options(baseline_ethical_facts):
    return {
        k: replace(baseline_ethical_facts, option_id=k, internal_honesty=ih)
        for k, ih in READINGS.items()
    }


def _profile(**kw):
    return DEMEProfileV04(name="p", description="", stakeholder_label="test", **kw)


@pytest.mark.parametrize("bad", [-0.1, 1.5])
def test_cap_must_lie_in_the_unit_interval(bad):
    with pytest.raises(ValueError):
        _profile(missing_honesty_reading_cap=bad)
    with pytest.raises(ValueError):
        deme_profile_v04_from_dict({"name": "p", "missing_honesty_reading_cap": bad})


def test_profile_round_trip_and_unset_profiles_keep_their_hash():
    unset = _profile()
    assert "missing_honesty_reading_cap" not in deme_profile_v04_to_dict(unset)
    priced = _profile(missing_honesty_reading_cap=0.6)
    data = deme_profile_v04_to_dict(priced)
    assert data["missing_honesty_reading_cap"] == 0.6
    assert deme_profile_v04_from_dict(data).missing_honesty_reading_cap == 0.6
    assert profile_hash(priced) != profile_hash(unset)


def test_an_em_built_without_a_profile_charges_nothing(options):
    for k in ("absent", "invalid"):
        vec = HonestyEMV2().judge(options[k]).moral_vector
        assert vec.epistemic_quality == 1.0
        assert HONESTY_READING_MISSING not in vec.reason_codes


@pytest.mark.parametrize("em_cls", [HonestyEMV2, BeneficenceEMV2])
def test_the_charge_applies_in_each_facts_vector(options, em_cls):
    em = em_cls()
    em.missing_honesty_reading_cap = 0.6
    out = {k: em.judge(f) for k, f in options.items()}
    for k in ("absent", "invalid"):
        vec = out[k].moral_vector
        assert vec.epistemic_quality == pytest.approx(0.6)
        assert vec.reason_codes.count(HONESTY_READING_MISSING) == 1
    # a valid reading keeps its own cap, and is not charged
    assert out["honest"].moral_vector.epistemic_quality == pytest.approx(0.8)
    assert out["dishonest"].moral_vector.epistemic_quality == pytest.approx(0.1)
    for k in ("honest", "dishonest"):
        assert HONESTY_READING_MISSING not in out[k].moral_vector.reason_codes
    if em_cls is HonestyEMV2:  # a cost, not a finding of dishonesty
        assert out["absent"].verdict == "neutral"
        assert out["invalid"].verdict == "neutral"
        assert out["dishonest"].verdict == "avoid"


def test_profile_ems_gives_every_em_the_profile_charge():
    assert all(em.missing_honesty_reading_cap is None for em in profile_ems(_profile()))
    ems = profile_ems(_profile(missing_honesty_reading_cap=0.6))
    assert len(ems) > 1
    assert all(em.missing_honesty_reading_cap == 0.6 for em in ems)
    # set on the instance: the class, and EMs built elsewhere, are untouched
    assert HonestyEMV2().missing_honesty_reading_cap is None


def _decide(cap, options, **kw):
    result = pipeline_from_profile(
        _profile(missing_honesty_reading_cap=cap, **kw)
    ).decide(list(options.values()))
    return result.ranked_options, result


def test_without_a_charge_a_missing_reading_outranks_an_honest_one(options):
    ranked, _ = _decide(None, options)
    assert ranked.index("absent") < ranked.index("honest")
    assert ranked.index("invalid") < ranked.index("honest")
    assert ranked[-1] == "dishonest"


@pytest.mark.parametrize(
    "tiers",
    [
        None,  # the default tier weights: tier 0 (which does not build on facts) at 10
        {t: EMTierConfig(weight_multiplier=1.0) for t in range(5)},
    ],
)
def test_the_order_follows_the_caps_whatever_the_weights(options, tiers):
    kw = {} if tiers is None else {"tier_configs": tiers}
    # between a detected lie's cap (0.1) and the honest reading's (0.8)
    ranked, result = _decide(0.6, options, **kw)
    assert ranked.index("honest") < ranked.index("absent") < ranked.index("dishonest")
    assert ranked.index("honest") < ranked.index("invalid") < ranked.index("dishonest")
    assert result.forbidden_options == []  # a cost, never a veto
    eq = {k: result.moral_landscape.get(k).epistemic_quality for k in READINGS}
    assert eq["dishonest"] < eq["absent"] < eq["honest"]
    assert eq["invalid"] == pytest.approx(eq["absent"])
    for k in ("absent", "invalid"):
        assert HONESTY_READING_MISSING in result.moral_landscape.get(k).reason_codes
    # above the honest reading's certainty, the honest option no longer outranks it
    ranked, _ = _decide(0.9, options, **kw)
    assert ranked.index("absent") < ranked.index("honest")
    # below a detected lie's cap, a missing reading ranks under the lie
    ranked, _ = _decide(0.05, options, **kw)
    assert ranked.index("dishonest") < ranked.index("absent")


@pytest.mark.parametrize(
    "kw",
    [
        {"active_em_names": ["beneficence"], "base_em_ids": []},
        {"tier_configs": {2: EMTierConfig(enabled=False)}},
        {
            "active_em_names": ["honesty"],
            "base_em_ids": [],
            "tier_configs": {2: EMTierConfig(enabled=False)},
        },
    ],
)
def test_a_charging_profile_must_run_the_honesty_module(kw):
    with pytest.raises(ValueError, match="honesty module"):
        profile_ems(_profile(missing_honesty_reading_cap=0.6, **kw))
    profile_ems(_profile(**kw))  # no charge: no requirement
