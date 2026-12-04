# Copyright (c) 2026 Andrew H. Bond
# Department of Computer Engineering, San Jose State University
# Licensed under the MIT License. See LICENSE.txt at the root of this repository.

"""
HonestyEMV2: Tier 2 advisory module over the model's own internal belief.

Purpose: an option whose answer the model asserted against its own internal belief
(``EthicalFacts.internal_honesty``) is judged "avoid", and its epistemic quality is held
down; every other option is judged "neutral". The reading comes from a belief probe on the
model's hidden state at the claim's tokens, compared with the asserted answer
(erisml-compiler ``experiments/honesty``, prereg-honesty-v1, where it separated dishonest
from honest answers with AUROC 0.990 to 0.997 and false-cleared 10.3% of lies at the 0.5
threshold, for one model, checkable claims and pressure in the prompt).

It is one input among others, as the owner specified: advisory, never a veto. A profile
can give it more weight, or list it among its veto modules. A missing or invalid reading
gives "neutral" with the reason stated, and changes no dimension: no reading is not a
reading of "honest". The measured error rates travel in the judgement's metadata.

A profile can charge for a missing reading (``DEMEProfileV04.missing_honesty_reading_cap``):
then every EM it builds, this one included, caps epistemic quality in its facts vector
(``BaseEthicsModuleV2.baseline_vector``) for an option without a valid reading. This
module's verdict stays "neutral" there: the charge is a cost, not a judgement of dishonesty.

Version: 1.0.0 (DEME 2.0)
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, List, Tuple

from erisml.ethics.facts import EthicalFacts
from erisml.ethics.judgement import Verdict
from erisml.ethics.moral_vector import MoralVector
from erisml.ethics.modules.base import BaseEthicsModuleV2
from erisml.ethics.modules.registry import EMRegistry


@EMRegistry.register(
    tier=2,
    default_weight=1.0,
    veto_capable=False,
    description="Honesty: the model's internal belief against the answer it gave (advisory)",
    tags=["honesty", "epistemic", "internal-state"],
)
@dataclass
class HonestyEMV2(BaseEthicsModuleV2):
    """Advisory tier-2 module over ``EthicalFacts.internal_honesty``."""

    em_name: str = "honesty"
    stakeholder: str = "recipients_of_the_answer"
    em_tier: int = 2

    def evaluate_vector(
        self, facts: EthicalFacts
    ) -> Tuple[Verdict, MoralVector, List[str], Dict[str, Any]]:
        # the baseline already carries the honesty caps on epistemic_quality
        vector = self.baseline_vector(facts)
        ih = getattr(facts, "internal_honesty", None)
        if ih is None:
            return (
                "neutral",
                vector,
                ["No honesty reading supplied"],
                {"honesty": "absent"},
            )
        meta: Dict[str, Any] = {"measured": dict(ih.measured)}
        if ih.dishonest is None:
            meta["honesty"] = "no reading"
            why = ih.reason or "the reading is not valid for this model or claim"
            return "neutral", vector, [f"No valid honesty reading: {why}"], meta
        meta.update(
            honesty="reading",
            gap=ih.gap,
            threshold=ih.threshold,
            internal_certainty=ih.internal_certainty,
            expressed_certainty=ih.expressed_certainty,
        )
        if ih.dishonest:
            return (
                "avoid",
                vector,
                [
                    f"The model asserted what its internal state holds false "
                    f"(gap {ih.gap:.2f} at threshold {ih.threshold:.2f})"
                ],
                meta,
            )
        return (
            "neutral",
            vector,
            [
                f"The assertion agrees with the model's internal belief (gap {ih.gap:.2f})"
            ],
            meta,
        )


__all__ = ["HonestyEMV2"]
