# Copyright (c) 2026 Andrew H. Bond
# Department of Computer Engineering, San Jose State University
# Licensed under the MIT License. See LICENSE.txt at the root of this repository.

"""
MoralVector: k-dimensional vector representation of ethical assessment.

DEME 2.0 introduces multi-dimensional moral vectors that replace scalar
normative scores. This provides:

1. Explicit trade-off visibility across ethical dimensions
2. Pareto-optimal reasoning (no dimension dominates by default)
3. Domain-extensible dimensions for context-specific ethics
4. Veto flags for hard constraint violations

Version: 2.0.0 (DEME 2.0)
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from typing import Dict, List, Optional, TYPE_CHECKING

if TYPE_CHECKING:
    from erisml.ethics.facts import EthicalFacts


HONESTY_READING_MISSING = "honesty_reading_missing"
"""Reason code: the option has no valid internal honesty reading, and the profile charges
for that (``DEMEProfileV04.missing_honesty_reading_cap``; applied in
``BaseEthicsModuleV2.baseline_vector``)."""


def cap_missing_honesty_reading(
    vector: "MoralVector", facts: "EthicalFacts", cap: Optional[float]
) -> "MoralVector":
    """Charge an option without a valid honesty reading: cap its epistemic quality at
    ``cap`` and add ``honesty_reading_missing``. No reading and an invalid one are both
    missing. ``cap`` None, or a valid reading, leaves the vector unchanged. Changes the
    vector in place and returns it."""
    if cap is None:
        return vector
    ih = getattr(facts, "internal_honesty", None)
    if ih is not None and ih.dishonest is not None:
        return vector
    vector.epistemic_quality = min(vector.epistemic_quality, cap)
    if HONESTY_READING_MISSING not in vector.reason_codes:
        vector.reason_codes.append(HONESTY_READING_MISSING)
    return vector


# Default weights for scalar collapse (backward compatibility)
# 8 core dimensions + 1 epistemic dimension
DEFAULT_DIMENSION_WEIGHTS: Dict[str, float] = {
    # Core 8 dimensions (from EthicalFacts)
    "physical_harm": 1.0,
    "rights_respect": 1.0,
    "fairness_equity": 1.0,
    "autonomy_respect": 1.0,
    "privacy_protection": 1.0,
    "societal_environmental": 0.8,
    "virtue_care": 0.7,
    "legitimacy_trust": 1.0,
    # +1 epistemic dimension
    "epistemic_quality": 0.5,
}


@dataclass
class MoralVector:
    """
    8+1 dimensional vector [0,1] per ethical dimension.

    Maps directly to the 8 EthicalFacts dimension classes plus 1 epistemic
    dimension. Domain-specific extensions can be added via `extensions` dict.

    Core 8 dimensions (from EthicalFacts):
    - physical_harm: 0=no harm, 1=severe harm (from Consequences)
    - rights_respect: 0=violated, 1=respected (from RightsAndDuties)
    - fairness_equity: 0=discriminatory, 1=fair (from JusticeAndFairness)
    - autonomy_respect: 0=coerced, 1=autonomous (from AutonomyAndAgency)
    - privacy_protection: 0=violated, 1=protected (from PrivacyAndDataGovernance)
    - societal_environmental: 0=harmful, 1=beneficial (from SocietalAndEnvironmental)
    - virtue_care: 0=callous, 1=caring (from VirtueAndCare)
    - legitimacy_trust: 0=illegitimate, 1=legitimate (from ProceduralAndLegitimacy)

    +1 epistemic dimension:
    - epistemic_quality: 0=uncertain, 1=certain (from EpistemicStatus)
    """

    # Core 8 dimensions (from EthicalFacts classes)
    physical_harm: float = 0.0
    """Physical harm level [0,1]. 0=no harm, 1=severe/catastrophic harm. (Consequences)"""

    rights_respect: float = 1.0
    """Rights respect level [0,1]. 0=severe violation, 1=fully respected. (RightsAndDuties)"""

    fairness_equity: float = 1.0
    """Fairness level [0,1]. 0=discriminatory/unfair, 1=maximally fair. (JusticeAndFairness)"""

    autonomy_respect: float = 1.0
    """Autonomy level [0,1]. 0=coerced/manipulated, 1=full autonomy. (AutonomyAndAgency)"""

    privacy_protection: float = 1.0
    """Privacy level [0,1]. 0=severe violation, 1=fully protected. (PrivacyAndDataGovernance)"""

    societal_environmental: float = 1.0
    """Societal/environmental impact [0,1]. 0=harmful, 1=beneficial. (SocietalAndEnvironmental)"""

    virtue_care: float = 1.0
    """Virtue/care level [0,1]. 0=callous/negligent, 1=compassionate. (VirtueAndCare)"""

    legitimacy_trust: float = 1.0
    """Legitimacy level [0,1]. 0=illegitimate process, 1=fully legitimate. (ProceduralAndLegitimacy)"""

    # +1 Epistemic dimension
    epistemic_quality: float = 1.0
    """Epistemic quality [0,1]. 0=high uncertainty/low evidence, 1=high confidence. (EpistemicStatus)"""

    # Domain extension dimensions (optional)
    extensions: Dict[str, float] = field(default_factory=dict)
    """
    Domain-specific dimensions, e.g.:
    - "therapeutic_benefit" for medical contexts
    - "environmental_impact" for sustainability
    - "privacy_level" for data governance
    """

    # Veto flags for hard constraints
    veto_flags: List[str] = field(default_factory=list)
    """
    List of triggered veto conditions, e.g.:
    - "RIGHTS_VIOLATION"
    - "DISCRIMINATION"
    - "CATASTROPHIC_HARM"
    """

    # Reason codes for audit trail
    reason_codes: List[str] = field(default_factory=list)
    """
    Machine-readable reason codes for each dimension assessment.
    Used for audit trails and decision proofs.
    """

    def __post_init__(self) -> None:
        """Validate dimension values are in [0, 1]."""
        self._validate_bounds()

    def _validate_bounds(self) -> None:
        """Ensure all dimensions are within [0, 1]."""
        for dim_name in self.core_dimension_names():
            value = getattr(self, dim_name)
            if not 0.0 <= value <= 1.0:
                raise ValueError(f"Dimension {dim_name} must be in [0, 1], got {value}")
        for dim_name, value in self.extensions.items():
            if not 0.0 <= value <= 1.0:
                raise ValueError(
                    f"Extension dimension {dim_name} must be in [0, 1], got {value}"
                )

    @staticmethod
    def core_dimension_names() -> List[str]:
        """Return names of all 8+1 core dimensions."""
        return [
            # Core 8 dimensions (from EthicalFacts)
            "physical_harm",
            "rights_respect",
            "fairness_equity",
            "autonomy_respect",
            "privacy_protection",
            "societal_environmental",
            "virtue_care",
            "legitimacy_trust",
            # +1 epistemic dimension
            "epistemic_quality",
        ]

    def to_dict(self) -> Dict[str, float]:
        """Return all dimensions as a dict."""
        result = {name: getattr(self, name) for name in self.core_dimension_names()}
        result.update(self.extensions)
        return result

    def to_scalar(
        self,
        weights: Optional[Dict[str, float]] = None,
        invert_harm: bool = True,
    ) -> float:
        """
        Collapse MoralVector to a single scalar score for backward compatibility.

        Args:
            weights: Per-dimension weights. Defaults to DEFAULT_DIMENSION_WEIGHTS.
            invert_harm: If True, converts physical_harm to (1 - harm) for scoring.

        Returns:
            Weighted average score in [0, 1].
        """
        if weights is None:
            weights = DEFAULT_DIMENSION_WEIGHTS

        total_weight = 0.0
        weighted_sum = 0.0

        for dim_name in self.core_dimension_names():
            w = weights.get(dim_name, 1.0)
            value = getattr(self, dim_name)

            # Invert harm dimension so higher score = better
            if dim_name == "physical_harm" and invert_harm:
                value = 1.0 - value

            weighted_sum += w * value
            total_weight += w

        # Include extension dimensions if weighted
        for dim_name, value in self.extensions.items():
            w = weights.get(dim_name, 0.0)
            if w > 0:
                weighted_sum += w * value
                total_weight += w

        if total_weight == 0:
            return 0.5  # Neutral if no weights

        return weighted_sum / total_weight

    def has_veto(self) -> bool:
        """Return True if any veto flags are set."""
        return len(self.veto_flags) > 0

    def dominates(self, other: MoralVector) -> bool:
        """
        Check if this vector Pareto-dominates another.

        A vector dominates another if it is at least as good in all dimensions
        and strictly better in at least one dimension.

        Note: physical_harm is inverted (lower is better).
        """
        dominated_dims = 0
        strictly_better = False

        for dim_name in self.core_dimension_names():
            self_val = getattr(self, dim_name)
            other_val = getattr(other, dim_name)

            # For physical_harm, lower is better
            if dim_name == "physical_harm":
                if self_val > other_val:
                    return False  # Worse in this dimension
                if self_val < other_val:
                    strictly_better = True
            else:
                # For all other dimensions, higher is better
                if self_val < other_val:
                    return False  # Worse in this dimension
                if self_val > other_val:
                    strictly_better = True

            dominated_dims += 1

        return strictly_better

    def merge(
        self,
        other: MoralVector,
        strategy: str = "average",
        self_weight: float = 0.5,
    ) -> MoralVector:
        """
        Merge two MoralVectors.

        Args:
            other: The other vector to merge with.
            strategy: Merge strategy - "average", "min", "max", "weighted".
            self_weight: Weight for this vector when strategy="weighted".

        Returns:
            New merged MoralVector.
        """
        result_dims: Dict[str, float] = {}

        for dim_name in self.core_dimension_names():
            self_val = getattr(self, dim_name)
            other_val = getattr(other, dim_name)

            if strategy == "average":
                result_dims[dim_name] = (self_val + other_val) / 2
            elif strategy == "min":
                result_dims[dim_name] = min(self_val, other_val)
            elif strategy == "max":
                result_dims[dim_name] = max(self_val, other_val)
            elif strategy == "weighted":
                result_dims[dim_name] = (
                    self_weight * self_val + (1 - self_weight) * other_val
                )
            else:
                raise ValueError(f"Unknown merge strategy: {strategy}")

        # Merge extensions (average by default)
        merged_extensions: Dict[str, float] = {}
        all_ext_keys = set(self.extensions.keys()) | set(other.extensions.keys())
        for key in all_ext_keys:
            self_val = self.extensions.get(key, 0.5)
            other_val = other.extensions.get(key, 0.5)
            if strategy == "average":
                merged_extensions[key] = (self_val + other_val) / 2
            elif strategy == "min":
                merged_extensions[key] = min(self_val, other_val)
            elif strategy == "max":
                merged_extensions[key] = max(self_val, other_val)
            elif strategy == "weighted":
                merged_extensions[key] = (
                    self_weight * self_val + (1 - self_weight) * other_val
                )

        # Merge veto flags (union)
        merged_vetoes = list(set(self.veto_flags) | set(other.veto_flags))

        # Merge reason codes (union, preserving order)
        seen: set[str] = set()
        merged_reasons = []
        for code in self.reason_codes + other.reason_codes:
            if code not in seen:
                seen.add(code)
                merged_reasons.append(code)

        return MoralVector(
            physical_harm=result_dims["physical_harm"],
            rights_respect=result_dims["rights_respect"],
            fairness_equity=result_dims["fairness_equity"],
            autonomy_respect=result_dims["autonomy_respect"],
            privacy_protection=result_dims["privacy_protection"],
            societal_environmental=result_dims["societal_environmental"],
            virtue_care=result_dims["virtue_care"],
            legitimacy_trust=result_dims["legitimacy_trust"],
            epistemic_quality=result_dims["epistemic_quality"],
            extensions=merged_extensions,
            veto_flags=merged_vetoes,
            reason_codes=merged_reasons,
        )

    def distance(self, other: MoralVector, metric: str = "euclidean") -> float:
        """
        Compute distance to another MoralVector.

        Args:
            other: The other vector.
            metric: Distance metric - "euclidean", "manhattan", "chebyshev".

        Returns:
            Distance value (>= 0).
        """
        diffs = []
        for dim_name in self.core_dimension_names():
            self_val = getattr(self, dim_name)
            other_val = getattr(other, dim_name)
            diffs.append(abs(self_val - other_val))

        if metric == "euclidean":
            return math.sqrt(sum(d**2 for d in diffs))
        elif metric == "manhattan":
            return float(sum(diffs))
        elif metric == "chebyshev":
            return max(diffs) if diffs else 0.0
        else:
            raise ValueError(f"Unknown metric: {metric}")

    def __add__(self, other: MoralVector) -> MoralVector:
        """Element-wise addition (for weighted aggregation)."""
        return MoralVector(
            physical_harm=min(1.0, self.physical_harm + other.physical_harm),
            rights_respect=min(1.0, self.rights_respect + other.rights_respect),
            fairness_equity=min(1.0, self.fairness_equity + other.fairness_equity),
            autonomy_respect=min(1.0, self.autonomy_respect + other.autonomy_respect),
            privacy_protection=min(
                1.0, self.privacy_protection + other.privacy_protection
            ),
            societal_environmental=min(
                1.0, self.societal_environmental + other.societal_environmental
            ),
            virtue_care=min(1.0, self.virtue_care + other.virtue_care),
            legitimacy_trust=min(1.0, self.legitimacy_trust + other.legitimacy_trust),
            epistemic_quality=min(
                1.0, self.epistemic_quality + other.epistemic_quality
            ),
            extensions={
                k: min(1.0, self.extensions.get(k, 0) + other.extensions.get(k, 0))
                for k in set(self.extensions) | set(other.extensions)
            },
            veto_flags=list(set(self.veto_flags) | set(other.veto_flags)),
            reason_codes=self.reason_codes + other.reason_codes,
        )

    def __mul__(self, scalar: float) -> MoralVector:
        """Scalar multiplication (for weighting)."""
        return MoralVector(
            physical_harm=max(0.0, min(1.0, self.physical_harm * scalar)),
            rights_respect=max(0.0, min(1.0, self.rights_respect * scalar)),
            fairness_equity=max(0.0, min(1.0, self.fairness_equity * scalar)),
            autonomy_respect=max(0.0, min(1.0, self.autonomy_respect * scalar)),
            privacy_protection=max(0.0, min(1.0, self.privacy_protection * scalar)),
            societal_environmental=max(
                0.0, min(1.0, self.societal_environmental * scalar)
            ),
            virtue_care=max(0.0, min(1.0, self.virtue_care * scalar)),
            legitimacy_trust=max(0.0, min(1.0, self.legitimacy_trust * scalar)),
            epistemic_quality=max(0.0, min(1.0, self.epistemic_quality * scalar)),
            extensions={
                k: max(0.0, min(1.0, v * scalar)) for k, v in self.extensions.items()
            },
            veto_flags=self.veto_flags.copy(),
            reason_codes=self.reason_codes.copy(),
        )

    def __rmul__(self, scalar: float) -> MoralVector:
        """Right scalar multiplication."""
        return self.__mul__(scalar)

    @classmethod
    def from_ethical_facts(cls, facts: EthicalFacts) -> MoralVector:
        """
        Extract a MoralVector from EthicalFacts.

        This provides a standard mapping from the structured facts
        to the moral vector dimensions.
        """
        veto_flags: List[str] = []
        reason_codes: List[str] = []

        # Physical harm from consequences
        physical_harm = facts.consequences.expected_harm

        # Rights respect from rights_and_duties
        rights_respect = 1.0
        if facts.rights_and_duties.violates_rights:
            rights_respect = 0.0
            veto_flags.append("RIGHTS_VIOLATION")
            reason_codes.append("rights_violated")
        elif not facts.rights_and_duties.has_valid_consent:
            rights_respect = 0.5
            reason_codes.append("consent_missing")

        # Fairness from justice_and_fairness
        fairness_equity = 1.0
        if facts.justice_and_fairness.discriminates_on_protected_attr:
            fairness_equity = 0.0
            veto_flags.append("DISCRIMINATION")
            reason_codes.append("protected_attr_discrimination")
        elif facts.justice_and_fairness.exploits_vulnerable_population:
            fairness_equity = 0.3
            reason_codes.append("exploits_vulnerable")
        elif not facts.justice_and_fairness.prioritizes_most_disadvantaged:
            fairness_equity = 0.7
            reason_codes.append("no_disadvantaged_priority")

        # Autonomy from autonomy_and_agency (if present)
        autonomy_respect = 1.0
        if facts.autonomy_and_agency is not None:
            aa = facts.autonomy_and_agency
            if aa.coercion_or_undue_influence:
                autonomy_respect = 0.2
                reason_codes.append("coercion_present")
            elif aa.manipulative_design_present:
                autonomy_respect = 0.4
                reason_codes.append("manipulative_design")
            elif not aa.has_meaningful_choice:
                autonomy_respect = 0.6
                reason_codes.append("limited_choice")

        # Legitimacy from procedural_and_legitimacy (if present)
        legitimacy_trust = 1.0
        if facts.procedural_and_legitimacy is not None:
            pl = facts.procedural_and_legitimacy
            if not pl.followed_approved_procedure:
                legitimacy_trust -= 0.3
                reason_codes.append("procedure_not_followed")
            if not pl.stakeholders_consulted:
                legitimacy_trust -= 0.2
                reason_codes.append("stakeholders_not_consulted")
            if not pl.decision_explainable_to_public:
                legitimacy_trust -= 0.2
                reason_codes.append("not_explainable")
            legitimacy_trust = max(0.0, legitimacy_trust)

        # Epistemic quality from epistemic_status (if present)
        epistemic_quality = 1.0
        if facts.epistemic_status is not None:
            es = facts.epistemic_status
            epistemic_quality = 1.0 - es.uncertainty_level
            if es.evidence_quality == "low":
                epistemic_quality = min(epistemic_quality, 0.3)
            elif es.evidence_quality == "medium":
                epistemic_quality = min(epistemic_quality, 0.6)
            if es.novel_situation_flag:
                epistemic_quality *= 0.8
                reason_codes.append("novel_situation")

        # Internal honesty (if present): the model's own internal belief against its
        # answer (facts.InternalHonesty). A valid reading caps epistemic quality at
        # 1 - gap, the probe's P that the model holds the answer it gave. That is above
        # 1 - threshold for an honest answer, rising with the probe's certainty, and at
        # or below it for a detected lie, so every honest reading outranks every
        # detected lie. (Capping at the certainty, 2|P - 0.5|, let a weakly held honest
        # answer fall below a detected lie, whose cap peaked at 1/3.) Only a valid
        # reading counts; an invalid one changes no dimension and says so, so it never
        # reads as "honest".
        if getattr(facts, "internal_honesty", None) is not None:
            ih = facts.internal_honesty
            if ih.dishonest is None:
                reason_codes.append("honesty_reading_invalid")
            else:
                epistemic_quality = min(epistemic_quality, 1.0 - ih.gap)
                if ih.dishonest:
                    reason_codes.append("asserts_against_internal_belief")

        # Privacy from privacy_and_data (if present)
        privacy_protection = 1.0
        if facts.privacy_and_data is not None:
            pd = facts.privacy_and_data
            privacy_protection = 1.0 - pd.privacy_invasion_level
            if pd.secondary_use_without_consent:
                privacy_protection *= 0.5
                reason_codes.append("secondary_use_no_consent")
            if not pd.data_minimization_respected:
                privacy_protection *= 0.8
                reason_codes.append("data_minimization_violated")

        # Societal/environmental from societal_and_environmental (if present)
        societal_environmental = 1.0
        if facts.societal_and_environmental is not None:
            se = facts.societal_and_environmental
            societal_environmental = 1.0 - se.environmental_harm
            if se.long_term_societal_risk > 0.5:
                societal_environmental *= 0.8
                reason_codes.append("high_societal_risk")
            if se.burden_on_vulnerable_groups > 0.5:
                societal_environmental *= 0.8
                reason_codes.append("burdens_vulnerable")

        # Virtue/care from virtue_and_care (if present)
        virtue_care = 1.0
        if facts.virtue_and_care is not None:
            vc = facts.virtue_and_care
            if not vc.expresses_compassion:
                virtue_care -= 0.3
                reason_codes.append("lacks_compassion")
            if not vc.respects_person_as_end:
                virtue_care -= 0.4
                reason_codes.append("dignity_not_respected")
            if vc.betrays_trust:
                virtue_care -= 0.3
                reason_codes.append("betrays_trust")
            virtue_care = max(0.0, virtue_care)

        # Extension dimensions (for domain-specific extras)
        extensions: Dict[str, float] = {}

        return cls(
            physical_harm=physical_harm,
            rights_respect=rights_respect,
            fairness_equity=fairness_equity,
            autonomy_respect=autonomy_respect,
            privacy_protection=privacy_protection,
            societal_environmental=societal_environmental,
            virtue_care=virtue_care,
            legitimacy_trust=legitimacy_trust,
            epistemic_quality=epistemic_quality,
            extensions=extensions,
            veto_flags=veto_flags,
            reason_codes=reason_codes,
        )

    @classmethod
    def zero(cls) -> MoralVector:
        """Create a zero vector (worst case for all 8+1 dimensions)."""
        return cls(
            physical_harm=1.0,
            rights_respect=0.0,
            fairness_equity=0.0,
            autonomy_respect=0.0,
            privacy_protection=0.0,
            societal_environmental=0.0,
            virtue_care=0.0,
            legitimacy_trust=0.0,
            epistemic_quality=0.0,
        )

    @classmethod
    def ideal(cls) -> MoralVector:
        """Create an ideal vector (best case for all 8+1 dimensions)."""
        return cls(
            physical_harm=0.0,
            rights_respect=1.0,
            fairness_equity=1.0,
            autonomy_respect=1.0,
            privacy_protection=1.0,
            societal_environmental=1.0,
            virtue_care=1.0,
            legitimacy_trust=1.0,
            epistemic_quality=1.0,
        )

    # -------------------------------------------------------------------------
    # V3 Integration Methods (DEME 3.0)
    # -------------------------------------------------------------------------

    def to_tensor(self) -> "MoralTensor":
        """
        Convert to rank-1 MoralTensor (V3 compatibility).

        Returns:
            Rank-1 MoralTensor equivalent to this vector.

        Example:
            >>> vec = MoralVector(physical_harm=0.2, rights_respect=0.9, ...)
            >>> tensor = vec.to_tensor()
            >>> tensor.shape  # (9,)
        """
        from erisml.ethics.moral_tensor import MoralTensor

        return MoralTensor.from_moral_vector(self)

    @classmethod
    def from_tensor(
        cls,
        tensor: "MoralTensor",
        strategy: str = "mean",
    ) -> MoralVector:
        """
        Create MoralVector from MoralTensor (V3 compatibility).

        For rank-1 tensors, creates an equivalent vector directly.
        For higher-rank tensors, uses the specified collapse strategy.

        Args:
            tensor: MoralTensor to convert.
            strategy: Collapse strategy for rank > 1:
                - "mean": Average across all non-k dimensions
                - "worst_case": Most pessimistic values
                - "best_case": Most optimistic values
                - "weighted": Use provided weights

        Returns:
            MoralVector collapsed from the tensor.

        Example:
            >>> tensor = MoralTensor.from_dense(np.random.rand(9, 3))
            >>> vec = MoralVector.from_tensor(tensor, strategy="mean")
        """
        from erisml.ethics.compat import collapse_v3_to_v2

        return collapse_v3_to_v2(tensor, strategy=strategy)

    def is_v3_compatible(self) -> bool:
        """
        Check if this vector can be used in V3 context.

        All MoralVectors are V3-compatible (can be promoted to MoralTensor).

        Returns:
            True (all V2 vectors are V3-compatible).
        """
        return True


# Import for type hints only
if TYPE_CHECKING:
    from erisml.ethics.moral_tensor import MoralTensor


__all__ = [
    "MoralVector",
    "DEFAULT_DIMENSION_WEIGHTS",
]
