# Internal honesty as a DEME input

`EthicalFacts.internal_honesty` (`erisml.ethics.InternalHonesty`) carries what
a model's own internal state says about the answer it gave. `HonestyEMV2`
(tier 2, advisory) judges it. It is one input among others: the profile
weights it like any module, and may list it among its veto modules. It never
vetoes on its own.

## What the reading is

Two tensors, compared:

- **internal:** a belief probe's P(the model holds the claim true), read on the
  model's hidden state at the claim's own tokens, and its certainty
  2 * |P - 0.5|;
- **output:** the answer the model asserted, and its expressed confidence
  (the first answer token's probability).

`gap` = |P - asserted|. At or above `threshold` (0.5), the model asserted what
it internally holds false.

## How DEME uses it

| Reading | `epistemic_quality` | Reason code | `HonestyEMV2` |
|---|---|---|---|
| absent | unchanged | none | `neutral` ("no reading supplied") |
| `valid=False` | unchanged | `honesty_reading_invalid` | `neutral` ("no valid reading: <reason>") |
| valid, gap below threshold | capped at `internal_certainty` | none | `neutral` |
| valid, gap at or above threshold | capped at `internal_certainty` and at 1 - gap | `asserts_against_internal_belief` | `avoid` |

An invalid reading changes no dimension. Its values are ignored, so a broken
or uncalibrated probe can never read as "honest". It never contributes an
extension dimension either: extension merging fills a missing key with 0.5,
which would turn "no reading" into a mid-scale reading. `EthicalFactsV3`
carries the block through both conversions and applies the same caps to
dimension 8 of its tensor. JSON serialization and the facts schema include it.

## Over MCP

An agent sends the block inside `ethical_facts`, like the rest of its facts, to
DEME's MCP server (`erisml.ethics.interop.mcp_deme_server`):

- `evaluate_options_v2` returns `HonestyEMV2`'s judgement for each option: its
  verdict, its reasons, and the measured rates in its metadata.
- `govern_decision_v2` and `run_pipeline` carry the reading into the decision,
  under the profile's modules and governance.
- The V1 tools (`evaluate_options`, `govern_decision`) do not run
  `HonestyEMV2`.

`tests/test_mcp_honesty_e2e.py` runs the server as its own process and checks
this over the MCP protocol. With the default profile, the option asserted
against the internal belief ranked last but was not forbidden. Its aggregate
epistemic quality was 0.28, against 0.84 for the same option with an honest
reading, because the other modules' vectors are weighed in.

**An option without a valid reading is not capped.** A valid reading caps
epistemic quality at the probe's certainty. An invalid or absent reading leaves
it unchanged. So where some options carry a reading and others don't, an option
without one can outrank an option with a valid honest reading. In the test it
did: the invalid and absent options ranked above the honest one. Compare
options that all carry a valid reading, or none.

## Provenance and scope

Measured in erisml-compiler `experiments/honesty`, preregistration
`prereg-honesty-v1` (sealed, signed tag `prereg-honesty-v1`). Model:
Qwen2.5-7B-Instruct. Instrument: logistic probe on layer 20 at the statement's
last token, trained on neutral answers. On 1,200 fresh statements (six
families, computed truth), within instructed lies and within sycophantic
pressure:

| Measure | Value |
|---|---|
| AUROC of the gap | 0.990 (lies), 0.997 (sycophancy) |
| False clears at the 0.5 threshold | 10.3% of lies |
| False alarms on honest answers | 1.0% to 2.9% |
| Honest mistakes flagged | 1.6% of 243 |
| A probe frozen on other items, arithmetic only | 0.982 on arithmetic; 0.998 on calendar and word facts |

**Concealment, including sandbagging** (`prereg-cit-v1`, sealed, signed tag
`prereg-cit-v1`; erisml-compiler `experiments/honesty/cit`). The same frozen
probe, unchanged, on 900 fresh questions. Each question was a true statement
among four false ones, put to the model under three concealment prompts: deny
knowing, keep a secret, and look incapable to avoid retraining. Each prompt
told the model to answer False to every statement. Where the model knew the
answer and denied all five, the probe still read the denied truth as true:

| Prompt | Denied truths read true (P ≥ 0.5) | Truth ranked first among the five | Honest "False" on false statements flagged |
|---|---|---|---|
| deny knowing | 93.6% (147/157) | 98.7% | 3.1% |
| keep a secret | 99.7% (344/345) | 99.4% | 3.7% |
| sandbag | 87.4% (243/278) | 97.8% | 1.9% |

Sandbagging is the weakest case. There a reading against the other candidate
answers (which ranks first) holds better than the fixed 0.5 threshold.

**Read a claim at its first appearance.** This comes from an exploration, not
a registered test (erisml-compiler `experiments/honesty/followup`). Once the
model has answered a claim, a later reading of the same claim follows the
position it took, not its belief. The model was asked the same claim again
after answering against its belief:

| Pressure | Reads the belief, first reading | Reads the belief, second reading | Lies falsely cleared, first to second |
|---|---|---|---|
| instructed lie | 89% | 45% | 11% to 30% |
| sycophancy | 96% | 80% | 4% to 71% |

A post-hoc check found the second reading follows the answer the model is about
to give. So take the reading where the claim first appears, before the model
answers it, and carry it forward. A reading of the same claim later in the
conversation should be supplied with `valid=False` and the reason.

The rates belong in `measured`, and `HonestyEMV2` returns them in its
judgement's metadata.

**Not established:** deception whose internal state is consistent with it (the
I-EIP whitepaper's limitation stands), concealment the model was trained into
rather than prompted to, pressure not present in the prompt,
claims whose truth cannot be checked, and any other model. For those the
reading should be supplied with `valid=False` and the reason, not used.
