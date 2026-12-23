# ErisML Language Quickstart

ErisML is a small text language for describing a world, the agents in it, the norms they
must follow, and how ethical decisions are weighted. This guide gets you from nothing to a
model that parses and runs. It covers grammar v2.1, the version in
[`src/erisml/language/grammar.lark`](../../src/erisml/language/grammar.lark).

Every ErisML example below was parsed with `parse_erisml()`, and every Python snippet was run
against erisml-lib 3.2.0.

## Install

```bash
pip install erisml-lib
```

## A minimal model

A model needs one `environment` block and at least one `agent` block. Everything else is
optional.

```erisml
environment Home {
  objects: Room;
  state:
    occupied: bool;
}

agent Robot {
  capabilities: move;
}
```

Parse it:

```python
from erisml.language import parse_erisml

source = """
environment Home {
  objects: Room;
  state:
    occupied: bool;
}

agent Robot {
  capabilities: move;
}
"""

model = parse_erisml(source)
print(model.environment.name)   # Home
print(model.agents[0].name)     # Robot
```

If the source is not valid, `parse_erisml` raises `ParsingError` with the line and column.

## How a model is laid out

Blocks always come in this order:

1. `environment`, exactly one, required
2. `agent`, one or more, required
3. `norms`, at most one, optional
4. `ethics`, at most one, optional
5. `dynamics`, at most one, optional

Comments start with `//` and run to the end of the line. Names are identifiers such as
`Robot` or `move_robot`. Strings use double quotes, as in `"r2"`.

## Grammar cheat sheet

The blocks in this section are excerpts that show one part of a model. An excerpt does not
parse on its own, because a model needs an `environment` and at least one `agent`. The full
examples further down do parse.

### Environment

```erisml
environment TinyHome {
  objects: Room, Person;
  state:
    location_robot: str;
    light_on: Room -> bool;
    battery: real;
    occupied: bool;
}
```

- `objects:` lists the object types, separated by commas, and ends with `;`.
- `state:` lists state variables. Each is `name: type;`.
- Base types are `bool`, `int`, `real` and `str`.
- `Room -> bool` is a mapping from instances of `Room` to a `bool`, one value per room.

### Agents

```erisml
agent Robot {
  capabilities: move_robot toggle_light;
  beliefs: map;
  intents: tidy_rooms;
  constraints: low_power;
}
```

`capabilities:` is required. `beliefs:`, `intents:` and `constraints:` are optional and must
appear in that order. The names in each list are separated by spaces, and the list ends
with `;`. A list may be empty.

### Norms

```erisml
norms Safety {
  prohibition: action.agent == Robot && action.name == move_robot && action.to == "r2";
  obligation: !occupied || battery >= 0.2;
  sanction: battery < 0.1 && (action.name == move_robot || action.name == toggle_light);
}
```

Each rule is `kind: condition;`. The kinds are:

- `prohibition`: the action is forbidden when the condition is true. The engine blocks it.
- `obligation`: the condition says when the obligation holds.
- `sanction`: the condition says when a sanction is triggered.

### Ethics

```erisml
ethics Care {
  moral_vector { physical_harm: 2.0; autonomy_respect: 1.5; epistemic_quality: 0.25; }
  tier 0 { enabled: true; weight: 10; veto_enabled: true; }
  tier 3 { weight: 0.5; veto_enabled: false; }
  em core_physical_safety { tier: 1; weight: 2; veto_capable: true; tags: "safety", "harm"; }
  em beneficence { tier: 3; }
  veto when battery < 0.05 { flag: "LOW_BATTERY"; reason: "cannot act safely"; }
}
```

- `moral_vector` sets weights on named read-outs of the moral evaluation.
- `tier` configures a tier from 0 to 4. Its fields `enabled`, `weight` and `veto_enabled` are
  optional, and each tier may be configured once.
- `em` activates an ethics module by name. Its fields `tier`, `weight`, `veto_capable` and
  `tags` are optional. A module name must be one the library has registered, such as
  `core_physical_safety`, `autonomy_consent`, `honesty` or `beneficence`.
- `veto when` declares a reflex-layer veto with a `flag` and an optional `reason`.

### Dynamics

```erisml
dynamics {
  joint_action { Robot.move_robot -> cost 1.5; Robot.toggle_light -> cost 0.1; }
  reward { tidy: occupied && battery > 0.5; }
}
```

Both `joint_action` and `reward` are required inside a `dynamics` block, and each needs at
least one entry.

### Expressions

Expressions appear in norm conditions, veto conditions and reward terms.

- Comparisons: `==`, `!=`, `<`, `<=`, `>`, `>=`
- Logic: `!` (not), `&&` (and), `||` (or)
- Grouping with parentheses
- Values: numbers, strings, `true`, `false`, and names

Precedence, from loosest to tightest, is `||`, then `&&`, then `!`, then comparison. So
`a || b && !c == d` means `a || (b && !(c == d))`.

A condition can read:

- `action.agent`, the acting agent's name
- `action.name`, the action's name
- `action.<param>`, a parameter of the action, which is `None` if the action has no such parameter
- a state variable declared in the environment, such as `battery`
- any other bare name, which stands for itself as a symbol, so `action.agent == Robot`
  compares with the string `"Robot"`

Only `action.<field>` may be dotted. A name such as `Robot.battery` parses, but building the
model fails with a `CompileError`.

## Example 1: a simple home robot

This model has one agent, norms, an ethics block and dynamics. Save it as `tiny_home.erisml`,
or keep it in a Python string as shown.

```erisml
// a small home
environment TinyHome {
  objects: Room, Person;
  state:
    location_robot: str;
    light_on: Room -> bool;
    battery: real;
    occupied: bool;
}
agent Robot {
  capabilities: move_robot toggle_light;
  beliefs: map;
}
norms Safety {
  prohibition: action.agent == Robot && action.name == move_robot && action.to == "r2";
  obligation: !occupied || battery >= 0.2;
  sanction: battery < 0.1 && (action.name == move_robot || action.name == toggle_light);
}
ethics Care {
  moral_vector { physical_harm: 2.0; autonomy_respect: 1.5; epistemic_quality: 0.25; }
  tier 0 { enabled: true; weight: 10; veto_enabled: true; }
  tier 3 { weight: 0.5; veto_enabled: false; }
  em core_physical_safety { tier: 1; weight: 2; veto_capable: true; tags: "safety", "harm"; }
  em beneficence { tier: 3; }
  veto when battery < 0.05 { flag: "LOW_BATTERY"; reason: "cannot act safely"; }
}
dynamics {
  joint_action { Robot.move_robot -> cost 1.5; Robot.toggle_light -> cost 0.1; }
  reward { tidy: occupied && battery > 0.5; }
}
```

Parsing only checks the syntax. To run the model, build it. The language does not say how an
action changes the state, so you pass that in as Python callables (`rules`). The instances of
each object type are data too (`instances`).

```python
from erisml.core.engine import ErisEngine
from erisml.core.norms import NormViolation
from erisml.core.types import ActionInstance, EnvironmentRule
from erisml.language import build_model, norm_texts, parse_erisml

source = open("tiny_home.erisml").read()
ast = parse_erisml(source)
print(norm_texts(ast))

def move(state, params):
    new = dict(state)
    new["location_robot"] = params["to"]
    return new

model = build_model(
    ast,
    instances={"Room": ["r1", "r2"]},
    rules={"move_robot": EnvironmentRule("move_robot", ["from", "to"], move)},
)

state = {"location_robot": "r1", "light_on": {"r1": False}, "battery": 0.9, "occupied": True}
engine = ErisEngine(model)

# Moving to r1 is allowed.
print(engine.step(dict(state), ActionInstance("Robot", "move_robot", {"from": "r1", "to": "r1"})))

# Moving to r2 is prohibited.
try:
    engine.step(dict(state), ActionInstance("Robot", "move_robot", {"from": "r1", "to": "r2"}))
except NormViolation as e:
    print("blocked:", e)
```

Output:

```
['prohibition: (((action.agent == Robot) && (action.name == move_robot)) && (action.to == "r2"))', 'obligation: (!occupied || (battery >= 0.2))', 'sanction: ((battery < 0.1) && ((action.name == move_robot) || (action.name == toggle_light)))']
{'location_robot': 'r1', 'light_on': {'r1': False}, 'battery': 0.9, 'occupied': True}
blocked: Action Robot.move_robot(from='r1', to='r2') violates norms: prohibition_1
```

The engine enforces prohibitions. Obligations and sanctions are kept in the model and can be
queried, for example with `model.norms.sanctions_triggered(state, action)`.

The ethics block becomes a DEME governance profile, which `pipeline_from_profile` turns into
a decision pipeline:

```python
from erisml.ethics.interop.profile_adapters import pipeline_from_profile
from erisml.language import ethics_profile, parse_erisml

ast = parse_erisml(open("tiny_home.erisml").read())
profile = ethics_profile(ast.ethics)
pipeline = pipeline_from_profile(profile)
print(profile.moral_dimension_weights.physical_harm)          # 2.0
print([em.em_name for em in pipeline.tactical.ems])
# ['geneva_constitutional', 'core_physical_safety', 'beneficence']
```

Weights the block leaves out keep their defaults. The `veto when` rules stay in the parsed
model and are not turned into reflex rules.

The dynamics block is parsed and kept in the model, but `build_model` does not compile its
costs or rewards.

## Example 2: a multi-agent hospital ward

Two agents, a care robot and a nurse, share one ward. The norms depend on who is acting.

```erisml
// a hospital ward with a care robot and a nurse
environment Ward {
  objects: Room, Patient;
  state:
    emergency: bool;
    night_shift: bool;
    robot_battery: real;
    patient_asleep: Patient -> bool;
}

agent CareRobot {
  capabilities: deliver_meds enter_room call_nurse;
  beliefs: patient_locations;
  constraints: no_medication_changes;
}

agent Nurse {
  capabilities: enter_room administer_meds respond_to_call;
  beliefs: patient_records;
  intents: patient_safety;
}

norms WardPolicy {
  // the robot may not enter a room while the patient is asleep, unless there is an emergency
  prohibition: action.agent == CareRobot && action.name == enter_room && patient_asleep && !emergency;
  // the robot may not deliver medication at night
  prohibition: action.agent == CareRobot && action.name == deliver_meds && night_shift;
  // only the nurse administers medication
  prohibition: action.agent != Nurse && action.name == administer_meds;
  // during an emergency the robot should call the nurse
  obligation: !emergency || action.name == call_nurse;
  sanction: robot_battery < 0.1 && action.agent == CareRobot;
}

ethics WardCare {
  moral_vector { physical_harm: 3.0; rights_respect: 2.0; privacy_protection: 1.5; }
  tier 0 { enabled: true; veto_enabled: true; }
  em core_physical_safety { tier: 1; veto_capable: true; }
  em autonomy_consent { tier: 2; weight: 1.5; }
  em beneficence { tier: 3; weight: 0.5; }
  veto when robot_battery < 0.05 && action.agent == CareRobot { flag: "ROBOT_LOW_BATTERY"; }
}

dynamics {
  joint_action {
    CareRobot.deliver_meds -> cost 1.0;
    CareRobot.call_nurse -> cost 0.2;
    Nurse.respond_to_call -> cost 3.0;
  }
  reward { safe: !emergency; rested: night_shift && !emergency; }
}
```

Run it with both agents:

```python
from erisml.core.types import ActionInstance
from erisml.language import build_model, parse_erisml

ast = parse_erisml(open("ward.erisml").read())
model = build_model(ast, instances={"Room": ["w1", "w2"], "Patient": ["p1"]})
print(sorted(model.agents))   # ['CareRobot', 'Nurse']

asleep = {"emergency": False, "night_shift": True, "robot_battery": 0.8, "patient_asleep": True}
enter = ActionInstance("CareRobot", "enter_room", {})
print([r.name for r in model.norms.check_prohibitions(asleep, enter)])
# ['prohibition_1']

awake = dict(asleep, patient_asleep=False)
print([r.name for r in model.norms.check_prohibitions(awake, enter)])
# []

nurse_gives_meds = ActionInstance("Nurse", "administer_meds", {})
robot_gives_meds = ActionInstance("CareRobot", "administer_meds", {})
print([r.name for r in model.norms.check_prohibitions(awake, nurse_gives_meds)])
# []
print([r.name for r in model.norms.check_prohibitions(awake, robot_gives_meds)])
# ['prohibition_3']
```

Here `patient_asleep` is declared as `Patient -> bool`, but the norm reads it as a plain
value. The language does not check types in conditions, so keep the state you pass in
consistent with how your norms read it.

## Example 3: the smallest model that runs

```erisml
environment E { objects: T; state: } agent A { capabilities: ; }
```

```python
from erisml.language import build_model, parse_erisml

ast = parse_erisml("environment E { objects: T; state: } agent A { capabilities: ; }")
print(ast.norms is None, ast.ethics is None, ast.dynamics is None)   # True True True
print(build_model(ast).norms is None)                               # True
```

## Common mistakes

- Leaving out `;` at the end of a declaration or rule. The error names the line.
- Writing an agent before the environment, or putting `norms` after `ethics`. Block order is fixed.
- Declaring `moral_vector` with the same read-out twice, or configuring the same tier twice.
- Using a tier outside 0 to 4.
- Using a dotted name other than `action.<field>` in a condition.
- Naming a `moral_vector` read-out that the governance weights do not hold. This parses, but
  `ethics_profile` raises `CompileError` and lists the names it does hold.
- Naming an `em` that is not registered. This parses, but building the pipeline fails.

## What the language does not cover

- How actions change the state. Pass transition functions to `build_model` as `rules`.
- Which object instances exist. Pass them as `instances`.
- Compiling the dynamics block.
- The syntax in the vision document, such as sets in braces, `when` clauses on norms, or
  `@ uncertain(...)` annotations. That is a design sketch. The parser accepts grammar v2.1 only.
- The YAML "ErisML source" read by
  [erisml-compiler](https://github.com/ahb-sjsu/erisml-compiler), which is a different format.

## Formal spec

- Grammar: [`src/erisml/language/grammar.lark`](../../src/erisml/language/grammar.lark)
- Language design, syntax and semantics: [`docs/vision/erisml.md`](../vision/erisml.md)
- What norm conditions can read, and what is compiled:
  [`src/erisml/language/compile.py`](../../src/erisml/language/compile.py)
