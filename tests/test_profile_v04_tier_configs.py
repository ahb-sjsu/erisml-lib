"""Tier configuration in DEME 2.0 profiles.

A profile read from a dict without ``tier_configs`` used to get ``{}``: every tier weighed
1 and every tier could veto, unlike the same profile built in Python (10/5/2/1/0.5, vetoes
in tiers 0-2). And the example profile ``scripts/em_profile_v04.json``, like the dialogue
script that writes such profiles, used the key ``weight`` where ``EMTierConfig`` takes
``weight_multiplier``, so neither could be loaded or run.

A profile that listed only some tiers, in Python or JSON, gave each tier it left out
weight 1 and a veto, so listing only tier 2 dropped tier 0 from 10 to 1. The ErisML
language compiler kept the defaults for the rest. Now every path does.
"""

from __future__ import annotations

import builtins
import importlib.util
import json
import sys
import types
from pathlib import Path

import pytest

from erisml.ethics.governance.config_v2 import GovernanceConfigV2, TierConfig
from erisml.ethics.interop.profile_adapters import pipeline_from_profile, profile_hash
from erisml.ethics.profile_v04 import (
    DEMEProfileV04,
    EMTierConfig,
    LayerConfiguration,
    default_tier_configs,
    deme_profile_v04_from_dict,
    deme_profile_v04_to_dict,
)

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"


def _python_profile(**kw):
    return DEMEProfileV04(
        name="p", description="", stakeholder_label="unspecified", **kw
    )


@pytest.mark.parametrize("data", [{"name": "p"}, {"name": "p", "tier_configs": None}])
def test_a_profile_without_tier_configs_gets_the_default_tiers(data):
    loaded = deme_profile_v04_from_dict(data)
    assert loaded.tier_configs == _python_profile().tier_configs
    assert {t: c.weight_multiplier for t, c in loaded.tier_configs.items()} == {
        0: 10.0,
        1: 5.0,
        2: 2.0,
        3: 1.0,
        4: 0.5,
    }
    assert {t for t, c in loaded.tier_configs.items() if c.veto_enabled} == {0, 1, 2}
    gov = loaded.to_governance_config()
    assert gov.tier_configs[3].veto_enabled is False
    assert gov.tier_configs[0].weight_multiplier == 10.0
    # and it is the same profile as the one built in Python, down to the proof's hash
    assert profile_hash(loaded) == profile_hash(_python_profile())


def test_tiers_given_are_kept_and_the_rest_get_their_defaults():
    tiers = {"2": {"enabled": False}, "3": {"weight_multiplier": 4.0}}
    loaded = deme_profile_v04_from_dict({"name": "p", "tier_configs": tiers})
    defaults = default_tier_configs()
    assert loaded.tier_configs == {
        **defaults,
        2: EMTierConfig(enabled=False),
        3: EMTierConfig(weight_multiplier=4.0),
    }
    empty = deme_profile_v04_from_dict({"name": "p", "tier_configs": {}})
    assert empty.tier_configs == defaults


def test_listing_one_tier_leaves_the_others_as_they_were():
    """Making tier 2 advisory must not change tier 0's weight or tier 3's veto, in the
    profile, in its governance config, or in a governance config built directly."""
    advisory = {2: EMTierConfig(weight_multiplier=2.0, veto_enabled=False)}
    profile = _python_profile(tier_configs=advisory)
    expected = {**default_tier_configs(), **advisory}
    assert profile.tier_configs == expected
    assert profile.get_tier_config(0).weight_multiplier == 10.0
    assert profile.get_tier_config(3).veto_enabled is False
    gov = profile.to_governance_config()
    direct = GovernanceConfigV2(
        tier_configs={2: TierConfig(weight_multiplier=2.0, veto_enabled=False)}
    )
    for config in (gov, direct):
        assert {
            t: (c.weight_multiplier, c.veto_enabled)
            for t, c in config.tier_configs.items()
        } == {t: (c.weight_multiplier, c.veto_enabled) for t, c in expected.items()}
    # the caller's dict is not changed
    assert list(advisory) == [2]


def test_a_profile_that_lists_every_tier_is_left_as_given():
    tiers = {t: EMTierConfig(weight_multiplier=1.0 + t) for t in (4, 3, 2, 1, 0)}
    profile = _python_profile(tier_configs=tiers)
    assert profile.tier_configs is tiers


def test_the_language_compiler_and_python_agree_on_unlisted_tiers():
    from erisml.language import ethics_profile, parse_erisml

    src = (
        "environment Home {\n"
        "  objects: Room;\n"
        "  state:\n"
        "    occupied: bool;\n"
        "}\n"
        "agent Robot {\n"
        "  capabilities: move_robot;\n"
        "  beliefs: map;\n"
        "}\n"
        "ethics Care {\n"
        "  tier 2 { weight: 2; veto_enabled: false; }\n"
        "  em core_physical_safety { tier: 1; }\n"
        "}\n"
    )
    compiled = ethics_profile(parse_erisml(src).ethics)
    python = _python_profile(
        tier_configs={2: EMTierConfig(weight_multiplier=2.0, veto_enabled=False)}
    )
    assert compiled.tier_configs == python.tier_configs


def test_a_profile_survives_the_round_trip():
    profile = _python_profile(tier_configs={1: EMTierConfig(weight_multiplier=3.0)})
    again = deme_profile_v04_from_dict(deme_profile_v04_to_dict(profile))
    assert again == profile
    assert profile_hash(again) == profile_hash(profile)


def test_the_example_profile_loads_with_its_tier_weights():
    data = json.loads((SCRIPTS / "em_profile_v04.json").read_text(encoding="utf-8"))
    profile = deme_profile_v04_from_dict(data)
    assert profile.name == "Medical_Steward_v1"
    assert {t: c.weight_multiplier for t, c in profile.tier_configs.items()} == {
        0: 1.0,
        1: 0.9,
        2: 0.8,
        3: 0.5,
        4: 0.3,
    }
    assert {t for t, c in profile.tier_configs.items() if c.veto_enabled} == {0, 1, 2}
    profile.to_governance_config()


def test_the_dialogue_script_builds_a_profile_that_loads(monkeypatch):
    if importlib.util.find_spec("yaml") is None:
        # the script imports yaml at the top; the functions tested here do not use it
        monkeypatch.setitem(sys.modules, "yaml", types.ModuleType("yaml"))
    spec = importlib.util.spec_from_file_location(
        "ethical_dialogue_cli_v05", SCRIPTS / "ethical_dialogue_cli_v05.py"
    )
    cli = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(cli)

    # tier 2 "Strongly", tier 3 "light weight", meta-governance on; then the layers:
    # reflex off, tactical by default (on), strategic on
    answers = iter(["2", "2", "y", "n", "", "y"])
    monkeypatch.setattr(builtins, "input", lambda *_: next(answers))
    tiers = cli.ask_tier_config()
    layers = cli.ask_layer_config()
    # the profile's own type: a dict was saved to JSON fine, but a profile built with it
    # in Python could not run
    assert layers == LayerConfiguration(
        reflex_enabled=False, tactical_enabled=True, strategic_enabled=True
    )
    pipeline_from_profile(_python_profile(tier_configs=tiers, layer_config=layers))
    assert {t: c.weight_multiplier for t, c in tiers.items()} == {
        0: 1.0,
        1: 0.9,
        2: 0.8,
        3: 0.3,
        4: 0.3,
    }

    profile = _python_profile(tier_configs=tiers, layer_config=layers)
    data = json.loads(json.dumps(deme_profile_v04_to_dict(profile)))
    again = deme_profile_v04_from_dict(data)
    assert again.tier_configs == tiers
    assert again.layer_config == layers
