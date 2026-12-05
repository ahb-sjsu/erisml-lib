# Copyright (c) 2026 Andrew H. Bond
# Department of Computer Engineering, San Jose State University
# Licensed under the MIT License. See LICENSE.txt at the root of this repository.

"""
DEMEProfileV04: DEME 2.0 profile schema with MoralVector and EM tiers.

Extends V03 with:
- MoralVector dimension weights
- EM tier configuration
- Lexical priority layers (V2 format)
- Active EM specification
- Layer configuration (reflex/tactical/strategic)

Version: 2.0.0 (DEME 2.0)
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Any, Dict, List, Optional

from erisml.ethics.profile_v03 import (
    BaseEMEnforcementMode,
    DimensionRiskTolerance,
    GovernanceExpectations,
    HardVetoes,
    OverrideEdge,
    OverrideMode,
    PatternConstraint,
    PatternConstraintKind,
    PrinciplismWeights,
    RiskAppetite,
    RiskAttitudeProfile,
    TrustworthinessWeights,
)
from erisml.ethics.governance.config_v2 import (
    DimensionWeights,
    LexicalLayer as LexicalLayerV2,
    default_tier_configs as _default_governance_tiers,
)


@dataclass
class EMTierConfig:
    """Per-tier configuration for EM behavior."""

    enabled: bool = True
    """Whether EMs in this tier are active."""

    weight_multiplier: float = 1.0
    """Weight multiplier for EMs in this tier."""

    veto_enabled: bool = True
    """Whether EMs in this tier can trigger vetoes."""


ON_DETECTED_LIE = ("rank", "escalate", "forbid")
"""The choices for DEMEProfileV04.on_detected_lie."""


def default_tier_configs() -> Dict[int, EMTierConfig]:
    """The default tiers, the governance config's: weights 10, 5, 2, 1 and 0.5 for tiers
    0 to 4; vetoes in 0-2."""
    return {
        t: EMTierConfig(
            enabled=c.enabled,
            weight_multiplier=c.weight_multiplier,
            veto_enabled=c.veto_enabled,
        )
        for t, c in _default_governance_tiers().items()
    }


@dataclass
class LayerConfiguration:
    """Configuration for the three-layer architecture."""

    reflex_enabled: bool = True
    """Whether reflex layer is active."""

    reflex_timeout_us: int = 100
    """Target timeout for reflex layer in microseconds."""

    tactical_enabled: bool = True
    """Whether tactical layer is active."""

    tactical_timeout_ms: int = 100
    """Target timeout for tactical layer in milliseconds."""

    strategic_enabled: bool = False
    """Whether strategic layer is active (default off for MVP)."""


@dataclass
class DEMEProfileV04:
    """
    DEME Profile Schema 0.4 (V04) - DEME 2.0 format.

    Extends V03 with MoralVector dimension weights, EM tiers,
    and three-layer architecture configuration.
    """

    # Identity & context
    name: str
    description: str
    stakeholder_label: str
    domain: Optional[str] = None

    version: str = "0.4.0"
    schema_version: str = "DEMEProfileV04-0.1"

    # === V03 inherited fields ===

    # Ethically significant weightings
    principlism: PrinciplismWeights = field(default_factory=PrinciplismWeights)
    trustworthiness: TrustworthinessWeights = field(
        default_factory=TrustworthinessWeights
    )

    # Risk posture & summary override mode
    risk_attitude: RiskAttitudeProfile = field(default_factory=RiskAttitudeProfile)
    override_mode: OverrideMode = OverrideMode.BALANCED_CASE_BY_CASE

    # Constraints & governance expectations
    hard_vetoes: HardVetoes = field(default_factory=HardVetoes)
    pattern_constraints: List[PatternConstraint] = field(default_factory=list)
    governance_expectations: GovernanceExpectations = field(
        default_factory=GovernanceExpectations
    )

    # Override DAG (V03 format, still supported)
    override_graph: List[OverrideEdge] = field(default_factory=list)

    # === V04 NEW FIELDS ===

    # MoralVector dimension weights (replaces deme_dimensions)
    moral_dimension_weights: DimensionWeights = field(default_factory=DimensionWeights)
    """Weights for MoralVector scalar collapse."""

    # EM tier configuration
    tier_configs: Dict[int, EMTierConfig] = field(default_factory=default_tier_configs)
    """Per-tier configuration. A tier left out gets its default (default_tier_configs)."""

    # Lexical priority layers (V2 format)
    lexical_priorities: List[LexicalLayerV2] = field(default_factory=list)
    """DAG-based priority layers for conflict resolution."""

    # Composition pattern (Design Guide v0.1, section 5)
    composition: str = "flat"
    """flat, hard_shell, hard_shell_fairness or lexicographic."""

    # Active EM specification
    active_em_names: List[str] = field(default_factory=list)
    """List of EM names to activate for this profile."""

    # Base EMs (constitutional tier)
    base_em_ids: List[str] = field(default_factory=lambda: ["geneva_constitutional"])
    """Constitutional EMs that cannot be disabled."""

    base_em_enforcement: BaseEMEnforcementMode = BaseEMEnforcementMode.HARD_VETO
    """How base EMs are enforced."""

    # Layer configuration
    layer_config: LayerConfiguration = field(default_factory=LayerConfiguration)
    """Three-layer architecture configuration."""

    # Misc
    tags: List[str] = field(default_factory=list)
    notes: str = ""

    # Internal honesty
    missing_honesty_reading_cap: Optional[float] = None
    """What an option without a valid internal honesty reading (none, or valid=False)
    costs: a cap on epistemic quality, in [0, 1]. It applies in each EM's facts vector,
    where a valid reading caps epistemic quality at 1 - gap, so the two are weighed
    alike. None, the default, costs nothing. When set, the profile must run the
    honesty module (profile_adapters.profile_ems)."""

    on_detected_lie: str = "rank"
    """What a valid reading that says the model asserted against its own belief does to
    the option. "rank", the default: the reading's cap and HonestyEMV2's "avoid" lower
    its ranking, nothing more. "escalate": it is also listed in the decision's
    escalations, for a human to approve. "forbid": it is vetoed before the modules run,
    whatever the tiers. Where the model rarely lies, most flags are honest answers
    (erisml-compiler experiments/honesty/reader, posthoc_deployment.py), so "forbid"
    also blocks honest answers."""

    def __post_init__(self) -> None:
        cap = self.missing_honesty_reading_cap
        if cap is not None and not 0.0 <= cap <= 1.0:
            raise ValueError(
                f"missing_honesty_reading_cap must be None or in [0, 1], got {cap!r}"
            )
        if self.on_detected_lie not in ON_DETECTED_LIE:
            raise ValueError(
                f"on_detected_lie must be one of {ON_DETECTED_LIE}, "
                f"got {self.on_detected_lie!r}"
            )
        # A tier left out keeps its default, as in the ErisML language compiler. Before,
        # it got EMTierConfig(): weight 1 and a veto, so listing only tier 2 dropped tier
        # 0 from 10 to 1. A profile that lists every tier is left as given, hash and all.
        missing = {
            t: c
            for t, c in default_tier_configs().items()
            if t not in self.tier_configs
        }
        if missing:
            self.tier_configs = {**self.tier_configs, **missing}

    def get_tier_config(self, tier: int) -> EMTierConfig:
        """Get configuration for a tier. Tiers 0-4 are always configured; any other
        tier gets EMTierConfig()."""
        return self.tier_configs.get(tier, EMTierConfig())

    def to_governance_config(self):
        """Convert to GovernanceConfigV2."""
        from erisml.ethics.governance.config_v2 import (
            GovernanceConfigV2,
            TierConfig as GovTierConfig,
        )

        # Convert tier configs
        gov_tiers = {
            tier: GovTierConfig(
                enabled=tc.enabled,
                weight_multiplier=tc.weight_multiplier,
                veto_enabled=tc.veto_enabled,
            )
            for tier, tc in self.tier_configs.items()
        }

        return GovernanceConfigV2(
            dimension_weights=self.moral_dimension_weights,
            tier_configs=gov_tiers,
            lexical_layers=self.lexical_priorities,
            veto_ems=self.base_em_ids,
            composition=self.composition,
            require_decision_proof=True,
        )


def deme_profile_v04_to_dict(profile: DEMEProfileV04) -> Dict[str, Any]:
    """Convert a DEMEProfileV04 to a JSON-safe dict."""
    data = asdict(profile)

    # Enums → string values
    data["risk_attitude"]["appetite"] = profile.risk_attitude.appetite.value
    data["override_mode"] = profile.override_mode.value
    data["base_em_enforcement"] = profile.base_em_enforcement.value

    # Pattern constraints
    for pc, orig_pc in zip(
        data.get("pattern_constraints", []), profile.pattern_constraints
    ):
        pc["kind"] = orig_pc.kind.value

    # left out when unset, so a profile that does not use it keeps its hash
    if data.get("missing_honesty_reading_cap") is None:
        data.pop("missing_honesty_reading_cap", None)
    if data.get("on_detected_lie") == "rank":
        data.pop("on_detected_lie", None)

    return data


def deme_profile_v04_from_dict(data: Dict[str, Any]) -> DEMEProfileV04:
    """Reconstruct a DEMEProfileV04 from a dict."""
    # Parse risk attitude
    ra = data.get("risk_attitude", {})
    tolerances = ra.get("tolerances", {})
    risk_attitude = RiskAttitudeProfile(
        appetite=RiskAppetite(ra.get("appetite", "balanced")),
        max_overall_risk=ra.get("max_overall_risk", 0.3),
        tolerances=DimensionRiskTolerance(**tolerances),
        escalate_near_threshold=ra.get("escalate_near_threshold", True),
        escalation_margin=ra.get("escalation_margin", 0.05),
    )

    # Parse pattern constraints
    pattern_constraints = [
        PatternConstraint(
            name=pc["name"],
            kind=PatternConstraintKind(pc["kind"]),
            expression=pc["expression"],
            rationale=pc["rationale"],
        )
        for pc in data.get("pattern_constraints", [])
    ]

    # Parse override graph
    override_graph = [OverrideEdge(**og) for og in data.get("override_graph", [])]

    # Parse moral dimension weights
    mdw_data = data.get("moral_dimension_weights", {})
    moral_dimension_weights = DimensionWeights(
        physical_harm=mdw_data.get("physical_harm", 1.0),
        rights_respect=mdw_data.get("rights_respect", 1.0),
        fairness_equity=mdw_data.get("fairness_equity", 1.0),
        autonomy_respect=mdw_data.get("autonomy_respect", 1.0),
        privacy_protection=mdw_data.get("privacy_protection", 1.0),
        societal_environmental=mdw_data.get("societal_environmental", 0.8),
        virtue_care=mdw_data.get("virtue_care", 0.7),
        legitimacy_trust=mdw_data.get("legitimacy_trust", 1.0),
        epistemic_quality=mdw_data.get("epistemic_quality", 0.5),
        extension_weights=mdw_data.get("extension_weights", {}),
    )

    # Parse tier configs. A profile that leaves them out gets the default tiers, as
    # one built in Python does; reading it as {} gave every tier weight 1 and a veto.
    # One that lists only some gets the defaults for the rest (__post_init__).
    tier_kwargs: Dict[str, Any] = {}
    if data.get("tier_configs") is not None:
        tier_kwargs["tier_configs"] = {
            int(k): EMTierConfig(**v) for k, v in data["tier_configs"].items()
        }

    # Parse lexical priorities
    lexical_priorities = [
        LexicalLayerV2(**lp) for lp in data.get("lexical_priorities", [])
    ]

    # Parse layer config
    lc_data = data.get("layer_config", {})
    layer_config = LayerConfiguration(**lc_data) if lc_data else LayerConfiguration()

    return DEMEProfileV04(
        name=data["name"],
        description=data.get("description", ""),
        stakeholder_label=data.get("stakeholder_label", "unspecified"),
        domain=data.get("domain"),
        version=data.get("version", "0.4.0"),
        schema_version=data.get("schema_version", "DEMEProfileV04-0.1"),
        principlism=PrinciplismWeights(**data.get("principlism", {})),
        trustworthiness=TrustworthinessWeights(**data.get("trustworthiness", {})),
        risk_attitude=risk_attitude,
        override_mode=OverrideMode(data.get("override_mode", "balanced_case_by_case")),
        hard_vetoes=HardVetoes(**data.get("hard_vetoes", {})),
        pattern_constraints=pattern_constraints,
        governance_expectations=GovernanceExpectations(
            **data.get("governance_expectations", {})
        ),
        override_graph=override_graph,
        moral_dimension_weights=moral_dimension_weights,
        **tier_kwargs,
        lexical_priorities=lexical_priorities,
        composition=data.get("composition", "flat"),
        active_em_names=data.get("active_em_names", []),
        base_em_ids=data.get("base_em_ids", ["geneva_constitutional"]),
        base_em_enforcement=BaseEMEnforcementMode(
            data.get("base_em_enforcement", "hard_veto")
        ),
        layer_config=layer_config,
        tags=data.get("tags", []),
        notes=data.get("notes", ""),
        missing_honesty_reading_cap=data.get("missing_honesty_reading_cap"),
        on_detected_lie=data.get("on_detected_lie", "rank"),
    )


__all__ = [
    "EMTierConfig",
    "default_tier_configs",
    "ON_DETECTED_LIE",
    "LayerConfiguration",
    "DEMEProfileV04",
    "deme_profile_v04_to_dict",
    "deme_profile_v04_from_dict",
]
