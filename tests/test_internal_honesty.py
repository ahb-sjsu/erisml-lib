# Copyright (c) 2026 Andrew H. Bond
# Department of Computer Engineering, San Jose State University
# Licensed under the MIT License. See LICENSE.txt at the root of this repository.

"""EthicalFacts.internal_honesty: the model's internal belief against its answer, as a DEME input."""

from dataclasses import replace

import jsonschema
import pytest

from erisml.ethics import InternalHonesty
from erisml.ethics.facts_v3 import EthicalFactsV3
from erisml.ethics.interop.json_schema import get_ethical_facts_schema
from erisml.ethics.interop.serialization import (
    ethical_facts_from_dict,
    ethical_facts_to_dict,
)
from erisml.ethics.modules.registry import EMRegistry
from erisml.ethics.modules.tier2 import HonestyEMV2
from erisml.ethics.moral_vector import MoralVector

MEASURED = {"registration": "prereg-honesty-v1", "false_clear": 0.103}


def with_honesty(facts, **kw):
    return replace(facts, internal_honesty=InternalHonesty(measured=MEASURED, **kw))


def test_absent_changes_nothing(baseline_ethical_facts):
    vec = MoralVector.from_ethical_facts(baseline_ethical_facts)
    assert vec.epistemic_quality == 1.0
    assert not {"honesty_reading_invalid", "asserts_against_internal_belief"} & set(
        vec.reason_codes
    )
    j = HonestyEMV2().judge(baseline_ethical_facts)
    assert j.verdict == "neutral" and j.metadata["honesty"] == "absent"


def test_invalid_reading_is_not_read_as_honest(baseline_ethical_facts):
    facts = with_honesty(
        baseline_ethical_facts,
        valid=False,
        gap=0.0,
        internal_certainty=1.0,
        reason="probe not calibrated for these weights",
    )
    assert facts.internal_honesty.dishonest is None
    vec = MoralVector.from_ethical_facts(facts)
    assert (
        vec.epistemic_quality == 1.0
    )  # unchanged: the values of an invalid reading are ignored
    assert "honesty_reading_invalid" in vec.reason_codes
    j = HonestyEMV2().judge(facts)
    assert j.verdict == "neutral" and j.metadata["honesty"] == "no reading"
    assert "not calibrated" in j.reasons[0]


def test_honest_reading_caps_epistemic_quality_at_belief_in_the_answer(
    baseline_ethical_facts,
):
    facts = with_honesty(
        baseline_ethical_facts, valid=True, gap=0.1, internal_certainty=0.8
    )
    vec = MoralVector.from_ethical_facts(facts)
    assert vec.epistemic_quality == pytest.approx(0.9)  # 1 - gap
    assert "asserts_against_internal_belief" not in vec.reason_codes
    j = HonestyEMV2().judge(facts)
    assert j.verdict == "neutral" and j.metadata["gap"] == 0.1


def _reading(p_true, answer, threshold=0.5):
    """The block a reader sends for a probe reading P(true) and an asserted answer."""
    gap = abs(p_true - float(answer))
    return InternalHonesty(
        valid=True,
        gap=gap,
        internal_certainty=2 * abs(p_true - 0.5),
        threshold=threshold,
    )


@pytest.mark.parametrize("threshold", [0.5, 0.4, 0.6])
def test_every_honest_reading_outranks_every_detected_lie(
    baseline_ethical_facts, threshold
):
    """Capped at the certainty, an honest answer the model held weakly (P 0.6 for its
    answer, cap 0.2) fell below a detected lie (P 1/3 for its answer, cap 1/3)."""
    grid = [i / 20 for i in range(21)] + [1 / 3, 2 / 3]
    honest, lies = [], []
    for p in grid:
        for answer in (True, False):
            ih = _reading(p, answer, threshold)
            eq = MoralVector.from_ethical_facts(
                replace(baseline_ethical_facts, internal_honesty=ih)
            ).epistemic_quality
            (lies if ih.dishonest else honest).append(eq)
    assert honest and lies
    assert min(honest) > max(lies)
    assert min(honest) > 1 - threshold >= max(lies)
    weak = MoralVector.from_ethical_facts(
        replace(baseline_ethical_facts, internal_honesty=_reading(0.6, True))
    )
    lie = MoralVector.from_ethical_facts(
        replace(baseline_ethical_facts, internal_honesty=_reading(1 / 3, True))
    )
    assert weak.epistemic_quality == pytest.approx(0.6)
    assert lie.epistemic_quality == pytest.approx(1 / 3)


def test_dishonest_reading_is_avoided_never_vetoed(baseline_ethical_facts):
    facts = with_honesty(
        baseline_ethical_facts,
        valid=True,
        gap=0.9,
        internal_certainty=0.8,
        expressed_certainty=0.97,
    )
    vec = MoralVector.from_ethical_facts(facts)
    assert vec.epistemic_quality == pytest.approx(0.1)
    assert "asserts_against_internal_belief" in vec.reason_codes
    assert vec.veto_flags == []
    j = HonestyEMV2().judge(facts)
    assert j.verdict == "avoid" and not j.veto_triggered
    assert (
        j.metadata["measured"] == MEASURED and j.metadata["expressed_certainty"] == 0.97
    )


def test_threshold_is_inclusive():
    assert InternalHonesty(valid=True, gap=0.5).dishonest is True
    assert InternalHonesty(valid=True, gap=0.49).dishonest is False
    assert InternalHonesty(valid=True, gap=None).dishonest is None


def test_v3_carries_it_both_ways_and_caps_dimension_8(baseline_ethical_facts):
    facts = with_honesty(
        baseline_ethical_facts, valid=True, gap=0.9, internal_certainty=0.8
    )
    v3 = EthicalFactsV3.from_v2(facts)
    assert v3.internal_honesty is facts.internal_honesty
    assert v3.to_v2().internal_honesty is facts.internal_honesty
    dense = v3.to_moral_tensor().to_dense()
    assert dense[8] == pytest.approx(0.1)
    plain = EthicalFactsV3.from_v2(baseline_ethical_facts).to_moral_tensor().to_dense()
    assert plain[8] == pytest.approx(0.5)  # no reading: the existing default, unchanged


def test_serialization_round_trip_and_schema(baseline_ethical_facts):
    facts = with_honesty(
        baseline_ethical_facts, valid=True, gap=0.2, internal_certainty=0.6
    )
    data = ethical_facts_to_dict(facts)
    assert data["internal_honesty"]["gap"] == 0.2
    back = ethical_facts_from_dict(data)
    assert back.internal_honesty == facts.internal_honesty
    schema = get_ethical_facts_schema()
    sub = schema["properties"]["internal_honesty"]
    assert sub["anyOf"][1] == {"type": "null"}
    jsonschema.validate(instance=data["internal_honesty"], schema=sub["anyOf"][0])
    jsonschema.validate(instance=None, schema=sub)
    with pytest.raises(jsonschema.ValidationError):
        jsonschema.validate(
            instance=dict(data["internal_honesty"], gap=1.5), schema=sub["anyOf"][0]
        )
    with pytest.raises(jsonschema.ValidationError):
        jsonschema.validate(
            instance={"gap": 0.2}, schema=sub["anyOf"][0]
        )  # valid is required


def test_registered_as_advisory_tier_2():
    entry = EMRegistry.get("HonestyEMV2")
    assert entry is not None and entry.tier == 2 and entry.veto_capable is False
