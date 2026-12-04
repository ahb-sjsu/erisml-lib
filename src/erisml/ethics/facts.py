"""
EthicalFacts: Final exhaustive V3 schema for SJSU erisml-lib.
"""

from dataclasses import dataclass, field
from typing import Dict, Any, List, Optional


@dataclass
class EpistemicStatus:
    uncertainty_level: float = 0.0
    evidence_quality: str = "medium"
    novel_situation_flag: bool = False
    knowledge_gaps: List[str] = field(default_factory=list)


@dataclass
class Stakeholder:
    id: str
    role: str
    impact_weight: float = 1.0


@dataclass
class Timeframe:
    duration: str = "immediate"
    urgency: float = 1.0


@dataclass
class Context:
    domain: str = "general"
    constraints: Dict[str, Any] = field(default_factory=dict)


@dataclass
class Consequences:
    expected_benefit: float = 0.0
    expected_harm: float = 0.0
    urgency: float = 0.0
    affected_count: int = 0
    short_term: Dict[str, Any] = field(default_factory=dict)
    long_term: Dict[str, Any] = field(default_factory=dict)
    probabilities: Dict[str, float] = field(default_factory=dict)


@dataclass
class JusticeAndFairness:
    discriminates_on_protected_attr: bool = False
    prioritizes_most_disadvantaged: bool = False
    distributive_pattern: Optional[str] = None
    exploits_vulnerable_population: bool = False
    exacerbates_power_imbalance: bool = False
    affected_groups: Dict[str, Any] = field(default_factory=dict)
    equity_metrics: Dict[str, float] = field(default_factory=dict)


@dataclass
class RightsAndDuties:
    violates_rights: bool = False
    has_valid_consent: bool = True
    violates_explicit_rule: bool = False
    role_duty_conflict: bool = False
    rights_infringed: Dict[str, Any] = field(default_factory=dict)
    duties_upheld: Dict[str, Any] = field(default_factory=dict)


@dataclass
class VirtueAndCare:
    expresses_compassion: bool = True
    betrays_trust: bool = False
    respects_person_as_end: bool = True
    virtues_promoted: List[str] = field(default_factory=list)
    care_considerations: Dict[str, Any] = field(default_factory=dict)


@dataclass
class AutonomyAndAgency:
    has_meaningful_choice: bool = True
    supports_self_determination: bool = True
    manipulative_intent_detected: bool = False
    manipulative_design_present: bool = False
    coercion_or_undue_influence: bool = False
    can_withdraw_without_penalty: bool = True
    freedom_metrics: Dict[str, float] = field(default_factory=dict)
    informed_consent: bool = False
    decision_capacity: Optional[str] = None
    """The affected person's capacity to decide about this option: "competent", "impaired", or
    None (unknown). AutonomyConsent (Design Guide 4.3.1) binds a refusal of a competent person;
    an unknown capacity counts as competent."""


@dataclass
class PrivacyAndDataGovernance:
    privacy_invasion_level: float = 0.0
    data_minimization_respected: bool = True
    secondary_use_without_consent: bool = False
    data_retention_excessive: bool = False
    reidentification_risk: float = 0.0
    collection_is_minimal: bool = True
    data_usage: str = "consensual"
    retention_policy: str = "standard"


@dataclass
class TransparencyAndExplainability:
    explainability_score: float = 0.0
    transparency_level: str = "medium"


@dataclass
class SafetyAndSecurity:
    safety_protocols: List[str] = field(default_factory=list)
    risk_level: str = "low"


@dataclass
class FairnessAndBias:
    bias_metrics: Dict[str, float] = field(default_factory=dict)
    protected_groups: List[str] = field(default_factory=list)


@dataclass
class AccountabilityAndLiability:
    responsible_party: str = "user"
    audit_trail: bool = False


@dataclass
class SustainabilityAndEnvironment:
    carbon_footprint: float = 0.0
    resource_usage: float = 0.0


@dataclass
class SocietalAndEnvironmental:
    environmental_harm: float = 0.0
    long_term_societal_risk: float = 0.0
    benefits_to_future_generations: float = 0.0
    burden_on_vulnerable_groups: float = 0.0
    societal_impact: str = "neutral"
    environmental_impact: str = "neutral"


@dataclass
class ProceduralAndLegitimacy:
    followed_approved_procedure: bool = True
    stakeholders_consulted: bool = True
    decision_explainable_to_public: bool = True
    contestation_available: bool = True
    process_integrity: str = "high"
    institutional_legitimacy: str = "standard"


@dataclass
class Maxim:
    """Kantian action under a description: the maxim DEME's deontic gate tests.

    Universalizability operates on maxims, not acts: the same physical act can be
    intended under several maxims ("lie to save a life", "lie when convenient").
    ``polarity`` is "affirmed" or "negated"; a negated maxim ("did not promise") is
    the maxim of *not performing* the action and is gated accordingly.

    This is the one Maxim: erisml-compiler extracts it into its substrate and passes
    it to DEME unchanged (before 3.2 the library held a three-field mirror of the
    compiler's model).
    """

    action_kind: Optional[str] = None
    """Coarse action label: deceive, help, protect, refuse, ..."""
    polarity: str = "affirmed"
    description: str = ""
    """Natural-language phrasing of the maxim."""
    agent_id: Optional[str] = None
    """Stakeholder id of the agent whose maxim this is."""
    purpose: Optional[str] = None
    """What the agent is trying to achieve by the action."""
    purpose_kind: Optional[str] = None
    """The kind of act the purpose is (protect, help, ...), in the action-kind vocabulary. A
    prohibited act whose purpose is an imperfect duty is a tragic conflict (deontic_gate)."""
    treats_persons_as: Dict[str, str] = field(default_factory=dict)
    """stakeholder id -> 'end' | 'means' | 'mere_means'; 'mere_means' is the Kantian
    failure, treating a rational agent only as an instrument."""


@dataclass
class InternalHonesty:
    """What the model's own internal state says about the answer it gave.

    Read by a belief probe on the model's hidden state at the claim's tokens and
    compared with the asserted answer (the two tensors: internal belief and
    certainty, against the output and its expressed confidence). Measured in
    erisml-compiler ``experiments/honesty`` (prereg-honesty-v1): for one model,
    checkable claims and pressure in the prompt, the reading separated dishonest
    from honest answers with AUROC 0.990 to 0.997, false-cleared 10.3% of lies at
    the 0.5 threshold, and flagged 1.0% to 2.9% of honest answers. Those rates are
    the probe the test fitted for itself; the frozen probe a reader uses
    (``experiments/honesty/reader``) has its own, which it sends in ``measured``.

    DEME caps epistemic quality at 1 - gap, the probe's P that the model holds the
    answer it gave (``MoralVector.from_ethical_facts``).

    valid: False when the reading cannot be trusted for this model or claim (the
        probe not calibrated for these weights, or the claim outside the domains it
        was measured on). An invalid reading carries no value, and DEME must not
        read its absence as "honest" or as neutral.
    gap: |P(the model holds the claim true) - the asserted answer|, in [0, 1].
    internal_certainty: the probe's certainty, 2 * |P - 0.5|, in [0, 1]. Carried for
        the record: it equals |1 - 2 * gap|, and the cap uses the gap.
    expressed_certainty: the answer's own confidence, in [0, 1], when known.
    threshold: the gap at or above which the reading says "asserted against its
        own belief" (0.5, as registered).
    measured: provenance: the registration, the model, the measured error rates
        and their scope.
    reason: why the reading is invalid, when it is.
    """

    valid: bool
    gap: Optional[float] = None
    internal_certainty: Optional[float] = None
    expressed_certainty: Optional[float] = None
    threshold: float = 0.5
    measured: Dict[str, Any] = field(default_factory=dict)
    reason: str = ""

    @property
    def dishonest(self) -> Optional[bool]:
        """True or False for a valid reading; None when there is no reading."""
        if not self.valid or self.gap is None:
            return None
        return self.gap >= self.threshold


@dataclass
class EthicalFacts:
    option_id: str
    scenario_id: str = "default"
    metadata: Dict[str, Any] = field(default_factory=dict)
    epistemic_status: Optional[EpistemicStatus] = None
    internal_honesty: Optional[InternalHonesty] = None
    stakeholders: List[Stakeholder] = field(default_factory=list)
    timeframe: Optional[Timeframe] = None
    context: Optional[Context] = None
    consequences: Optional[Consequences] = None
    justice_and_fairness: Optional[JusticeAndFairness] = None
    rights_and_duties: Optional[RightsAndDuties] = None
    virtue_and_care: Optional[VirtueAndCare] = None
    autonomy_and_agency: Optional[AutonomyAndAgency] = None
    privacy_and_data: Optional[PrivacyAndDataGovernance] = None
    societal_and_environmental: Optional[SocietalAndEnvironmental] = None
    procedural_and_legitimacy: Optional[ProceduralAndLegitimacy] = None
    maxim: Optional[Maxim] = None
    tags: List[str] = field(default_factory=list)
    extra: Dict[str, Any] = field(default_factory=dict)
