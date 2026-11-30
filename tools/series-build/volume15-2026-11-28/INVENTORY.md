# Volume 15 inventory (2026-11-28)

**What this is.** The owner asked (2026-11-28) to split *Geometric Ethics*, fold its domain
chapters into the series volumes of the same domain, and move speculative material from
Ethics and the other volumes into a new fifteenth volume, provisionally *Geometric
Conjectures*. On the owner's approval of an inventory first, this file lists what would move
and what each move touches. **No book was changed.**

**How it was made.** Fifteen reports in `reports/`, one per volume (two for Ethics: the core
and Part VI), each written by a read-only agent from a fresh clone of the volume's default
branch under [`RULES.md`](RULES.md). Commits surveyed: methods d910c92, ethics 401b9a5,
reasoning 149995b, economics a4483e7, law 1e50dfc, cognition 268e8dd, communication 22f0bb0,
medicine 4578fc5, education 7bf76da, politics 8f4a831, ai 2cc8c63, gastronomy b43823b,
aesthetics dc255d3, observation 9fb7888. The totals below come from `tally.py`, the
encyclopedia counts from `exposure.py` over observation-theory-campaigns 8174a98.

**Limits.** No volume was read in full; every report lists what it read in full and what it
only scanned (its header). Word counts are the agents' estimates. Seven findings were checked
by hand against the sources and all held (section 8). Three premises of the survey brief were
wrong and the agents corrected them (section 8).

## 1. Size

Rows and approximate words per disposition. STAY is not counted.

| volume | V15 | HOME | UNCLEAR | SIMULATED | ERRATA |
|---|---|---|---|---|---|
| 1 Methods | 10 / 2,800 | 4 / 10,100 (to Economics) | 4 / 7,100 | 7 / 5,200 | 2 / 450 |
| 2 Ethics, Parts I-V, VII, appendices | 25 / 11,100 | 0 | 22 / 27,000 | 2 / 700 | 11 / 1,500 |
| 2 Ethics, Part VI | 45 / 11,900 | 69 / 34,600 | 24 / 15,900 | 0 | 0 |
| 3 Reasoning | 34 / 10,800 | 4 / 3,700 | 16 / 17,800 | 6 / 4,600 | 7 / 1,400 |
| 4 Economics | 23 / 20,900 | 1 / 250 (to Law) | 8 / 2,500 | 3 / 1,800 | 1 / 340 |
| 5 Law | 12 / 4,400 | 0 | 10 / 11,600 | 3 / 2,700 | 13 / 4,600 |
| 6 Cognition | 29 / 22,000 | 4 / 1,500 (to AI) | 6 / 2,800 | 11 / 5,900 | 1 / 40 |
| 7 Communication | 21 / 9,600 | 0 | 10 / 1,900 | 0 | 7 / 1,200 |
| 8 Medicine | 44 / 11,500 | 0 | 9 / 2,400 | 7 / 2,700 | 0 |
| 9 Education | 18 / 7,200 | 0 | 6 / 1,400 | 2 / 650 | 0 |
| 10 Politics | 15 / 5,800 | 0 | 7 / 3,000 | 3 / 1,400 | 1 / 110 |
| 11 AI | 14 / 5,500 | 0 | 9 / 2,400 | 18 / 10,100 | 2 / 600 |
| 12 Gastronomy | 23 / 4,600 | 0 | 5 / 8,600 | 0 | 0 |
| 13 Aesthetics | 30 / 34,500 | 0 | 3 / 4,100 | 2 / 7,800 | 3 / 110 |
| 14 Observation | 5 / 440 | 0 | 10 / 4,700 | 2 / 180 | 6 / 4,600 |
| **total** | **348 / 163,000** | **82 / 50,000** | **149 / 113,000** | **66 / 44,000** | **54 / 15,000** |

What the numbers mean for the plan:

- **Volume 15 would be large.** The V15 candidates alone come to about 163,000 words, more
  than any current volume except *Reasoning*, and up to about 276,000 if every UNCLEAR row
  went the same way. Four volumes supply 60% of it: Aesthetics (34,500, mostly Chapters
  22-28 and 13 as whole chapters), Cognition (22,000), Economics (20,900, mostly Chapters 11
  and 15) and Ethics (23,000 across both parts).
- **The ERRATA and SIMULATED rows are not part of Volume 15.** Under the rules they are fixed
  in place. Many are already marked; the unmarked ones are in section 5 and can be repaired
  now, independent of any move.
- **HOME moves are almost all Ethics Part VI** (69 rows), plus four moves the survey found
  without being asked (section 3).

## 2. The Ethics split

**Part VI (Chapters 20-28), section by section** (report `geometric-ethics-part-vi.md`):

| chapter | home | HOME rows | notes |
|---|---|---|---|
| 20 Economics | Economics | 12 | Prediction 20.6 has a sealed registration (GE-P-2026-006) and moves home with its section, not to V15 |
| 21 Clinical ethics | Medicine | 10 | |
| 22 Jurisprudence | Law | 11 | Conjecture 22.1 is now stated for V4 ⋊ V4 and tagged a conjecture: V15, or into Law as the candidate restatement of Law's withdrawn D4 ⋊ D4 theorem (ruling S11) |
| 23 Finance | Economics | 7 | |
| 24 Theology | none found | 0 | about 4,700 words to V15; its per-religion "evidence" has no source (Ethics v1.29 open item 5); its Euthyphro reading conflicts with Communication §11.5.5 |
| 25 Environmental | Economics, in part | 5 | §25.1 and §§25.3-25.6 to Economics; the rest has no home (S8) |
| 26 AI ethics | AI | 11 | its COMPAS reading conflicts with Law Ch. 8's measured result (1.00-1.02 under matched comparison) |
| 27 Bioethics | Medicine | 12 | |
| 28 Military | none, except §28.10 to Medicine | 1 | Ch. 26 and Ch. 28 disagree on autonomous weapons; Politics has no chapter on war, climate, commons or religion (Politics report) |

Part VI totals: 69 HOME rows (about 34,600 words), 45 V15 (11,900), 24 UNCLEAR (15,900).
**No encyclopedia entry cites any Part VI chapter**, so the fold breaks no encyclopedia link.

**Each fold is a merge.** The Part VI report's section 4.4 lists every overlap with the target
chapters, with the claims that agree and those that conflict. The largest conflicts:

- Economics Ch. 7 still says the game-theory results are "*derived*, not fitted", which
  Ethics withdrew in v1.25 (a fitted reconstruction whose one out-of-sample test failed).
  Ethics Theorem 20.3(3) contradicts its own part (1) and Economics Theorems 21(3) and
  25(1). Economics Lemma 26 lacks the norm correction Ethics made to Lemma 20.1.
- Ethics Theorem 22.2 is an unqualified "if and only if" that Law Ch. 7 limits and partly
  calls a conjecture. Ethics says the Legal Bond Index is "computable from existing case
  databases"; Law Ch. 8 says none of its forms has been computed on legal data.
- The discount rate: Ethics says Stern and Nordhaus are "both wrong", Economics Ch. 15 says
  each is "correct on different dimensions". Ethics gives Stern's 0.1% as the social
  discount rate; it is his pure time preference.

**The rest of Ethics** (report `geometric-ethics-core.md`):

- V15 blocks: Chapter 13 (quantum normative dynamics, about 5,800 words; its seven
  Conjecture/Proposal ledger rows agree; Definitions 13.5-13.6 and the order-effect and CHSH
  measurements stay; Theorem 13.1 and Propositions 13.1-13.4 are conditional on conjectural
  definitions, UNCLEAR) and §19.13 (four canonicalization-tensor proposals, about 3,400
  words). Neither chapter is cited by the encyclopedia.
- Chapters 18-19 (artificial agents, DEME) could fold into *Geometric AI* (about 18,300
  words, UNCLEAR, ruling S9). Chapter 18 is cited by two encyclopedia entries (bond-index,
  no-escape-theorem).
- Harm conservation, withdrawn per the ledger, is still asserted in the text (checked by
  hand): §12.6 "The conservation law states …", §12.7 "does not 'heal with time'", §17.13
  "Harm conservation across re-description is supported", §18.8 "This is a fact about moral
  geometry". Law Ch. 9 cites it as a source. Ruling S14.

**What would remain in Ethics:** Parts I-V and VII minus the V15 rows, that is the framework
(manifold, tensor hierarchy, stratification, dynamics, symmetry, the measured evidence of
Chapter 17, the implementation), with Part VI replaced by pointers to the home volumes.

## 3. HOME moves found outside Ethics

- **Methods Ch. 7, Ch. 6's economic decision model and §2.7 → Economics** (about 10,100
  words). The two volumes disagree on six points: transferable dimensions, boundary
  penalties, loss aversion (a theorem in one, a hand-set construction in the other), the
  source of framing, the endowment-effect mechanism, and whether the default covariance is
  empirical.
- **Reasoning §8.7 → Ethics** (the Hohfeldian V4; its bond index matches Ethics 17.4),
  §14.4 and §14.5.1 → Communication, §14.6 → Economics. Reasoning Ch. 11 (alignment) could go
  to AI, but *Geometric AI* Ch. 3 cites it as the place where governance margin and
  corrigibility basin are formalized (UNCLEAR).
- **Cognition, four rows → AI** (transformer passages).
- **Economics, one row → Law Ch. 8.**
- **Methods Ch. 20 vs Communication** (UNCLEAR): the same hyperbolic classifier is reported
  at 98.6% in Methods and 74.3% in Communication (both numbers checked in the texts; whether
  the setups are identical was not).

## 4. Rulings needed

The rules leave these to the author. S1, S2, S3, S6 and S7 decide most of the words.

| # | ruling | where it bites |
|---|---|---|
| S1 | Does a proof in a program paper outside the series count as "a derivation in the series"? | Observation's Paper I legibility theorems (about 2,700 words, UNCLEAR); similar citations elsewhere |
| S2 | Unregistered prediction programmes: V15, or register them so they stay? | Medicine §17.3 (six predictions, recurring in about seven places), Education §16.3, Economics Ch. 16, Ethics Part VI (46 predictions without ledger rows) |
| S3 | Each volume's closing "what the domain teaches the general theory" chapter: whole to V15? | Education Ch. 17, Politics Ch. 17, AI Ch. 19, Communication Ch. 17 (unpublished; its claims recur in published §15.7, §16.9) |
| S4 | Simulated material inside a V15 unit: travel with it, marked, or cut? Recommended: travel, marked as simulated, since it illustrates that conjecture | Economics Ch. 11 Bear Stearns example (unmarked) |
| S5 | Theorems without a complete proof: theorem (proof owed), proposition, or posit? | AI 8.1, 12.1, 17.1, 18.1; Medicine 9.1, 11.1, 13.1 (parts 2-3), 16.1 (Medicine's own open item; Education Ch. 8 and 17 build on 13.1); Ethics Ch. 13 conditional theorems; Ethics Propositions 29.1-29.3 (ledger says Conjecture/Proposal, text has proofs) |
| S6 | Cognition's `[posited]` class covers both framework choices and claims about the world. The survey kept Part II as framework and sent the world claims (Piaget as topological transitions, disorders as geometric defects, transformer parts as the framework's objects) to V15 | about 16,600 of Cognition's 22,000 V15 words |
| S7 | Ethics Part VI's status note ("modeling interpretation, domain analogy, or speculative extension"): read passage by passage, as inventoried, or send all of Part VI to V15? | all of Part VI |
| S8 | Homes for Ethics Ch. 24 (theology), the rest of Ch. 25, Ch. 28 (Law Ch. 14 for international humanitarian law? Medicine for §28.10?), §26.6 (autonomous weapons) | about 4,700 words of Ch. 24 plus parts of 25 and 28 |
| S9 | Ethics Chapters 18-19 into *Geometric AI*? | about 18,300 words |
| S10 | Which form wins in each Part VI conflict. Under decision rules G1/G2 of the 2026-11-26 survey (the weaker, source-matching form) most are decided; seven are not (discount-rate model, Ostrom mapping, bubble definition, the bioethical complex and mandate formula, "double consent", AI's dimensions and alignment tax, the two autonomous-weapons accounts) | Part VI report §4.6 item 3 |
| S11 | Conjecture 22.1: V15, or into Law as the restatement candidate? | Law Ch. 5 |
| S12 | Registration GE-P-2026-006 (Prediction 20.6): move to Economics or keep in the Ethics ledger? | Ethics ledger |
| S13 | Law declares a `[Speculation/Extension.]` tag and never applies it: which passages was it meant for? | Law Ch. 14 and Ch. 15's implementation sections (most of Law's UNCLEAR words) |
| S14 | The harm-conservation and Noether residues | Ethics §§12.6, 12.7, 17.13, 18.8; Law Ch. 9 source note; Law's Noether account of liability conservation (Ch. 1, 8, 9, App. A.6) |
| S15 | Name, number and place of the new volume; whether it keeps a claim ledger | series-wide (section 6) |

## 5. Repairs that do not wait for the move

Errors and unmarked material the survey found. Items marked ✓ were checked by hand; the rest
are the agents' findings, with the report that has the details.

- **Reasoning:** the "~38% recovery ceiling" (§7.6, §9.7 and about 25 dependent passages)
  against Table 5.2, whose recovery column averages 49.6% ✓. *Resolved 2026-11-29 the other
  way round:* the executed notebook of the E2 run (`agi-hpc/benchmarks/executive_functions/
  executive-functions-benchmark-task-v4.ipynb`) prints recovery rates of 73, 29, 50, 20 and 20%
  and "Average recovery rate across models: 38%". The prose was right and Table 5.2 was wrong;
  the table is rebuilt from that run (section 10). The flip-rate guess was wrong too. "M3/M4 independent" survives in
  four places against a measured correlation of -0.98. §4.6's curvature claim appears to run
  against O'Neill's formula, and the BirdCLEF "invariance to amplitude scaling" looks false
  by direct calculation (both the agent's reading). Two worked examples (Ch. 5, Ch. 8) are
  simulated and unmarked.
- **Methods:** §5.7 and §20.3.3 say an accelerating and a decelerating coda give different
  topology; the agent derives that reversal is an isometry under the book's pipeline (its own
  derivation, unverified). §7.9 calls the default covariance "an empirical observation"
  where §21.8 classes it "Posited".
- **Economics:** Ch. 16 Prediction 5 (about nine independent factors) against the volume's
  own sealed low-rank result in `experiments/EVIDENCE.md` ✓ (whether the data are comparable
  is the author's call). The eris-econ loss-aversion range (1.0-3.53) is the model's own
  assumption but is cited as evidence in Ch. 0 and Ch. 1. Ch. 1 cites support in Appendix C
  that is not there. Sacred-value boundaries are fact in Ch. 3 and Prop. 14.1 and untested in
  Conjecture 16.1.
- **Law:** Ch. 2 L402 "these operations satisfy the dihedral relations" needs its own
  withdrawal marker; Ch. 5 L28, L41, L45, L223 rely on head-notes only; Ch. 9 cites the
  withdrawn harm conservation as a source.
- **Ethics:** the harm-conservation sentences ✓ (S14). §17.14 calls code size and "millions
  of simulated advice-column dilemmas" "definitive empirical validation" (unmarked). §17.4's
  Dear Ethicist "players" against the book's statement that no human test was run; §17.5
  "preliminary evidence" against CHANGES-v1.25. D4 unmarked in §17.11 Discovery 1; §5.3's
  sufficiency paragraph and App. E Objection 3 still argue the withdrawn nine-dimension
  completeness. Appendix F's dependency column uses v1.24 numbering; 58 of 158 ledger rows
  cite a v1.24 section that is wrong for v1.30; the row for the withdrawn Axiom A3 still reads
  "Modeling Axiom"; ledger IDs GE-PROP-20-1..3 name Chapter 20 for Propositions 29.1-29.3.
- **Medicine:** three fictional results unmarked (§11.8 transplant Bond Index 2.3x then
  1.4x; §8.6 twenty tracked patients; the Ch. 12 summary's "2.31x disparity ratio"). The
  Ch. 17-18 pilot is now marked.
- **Cognition:** Core Objects says the cognitive manifold is "Measured By: fMRI activation
  patterns", and the only fMRI in the book is the fictional character's. §2.11 says framing
  effects are larger for harder dilemmas "which is exactly what we observe", §12.8 says
  smaller, "a prediction confirmed by data"; neither cites data. The Ch. 12 box keeps "The
  human results are stunning in their clarity".
- **Communication:** §§11.5.4-11.5.6 read a classifier-transfer result as moral ontology and
  a resolution of Euthyphro, conflicting with Ethics Ch. 17 and Ch. 24. It reports 33% for
  the benchmark where Cognition and Reasoning say 38%.
- **AI:** one sentence of Definition 6.1 is refuted and unmarked; §4.1 still cites Ethics
  Ch. 14 (stale).
- **Gastronomy:** the running examples are fictional and unmarked (about 7,800 words); its
  three predictions of flavor's dimensionality disagree with each other.
- **Aesthetics:** the README calls the n=4998 result "pre-registered"; no registration is in
  the repository and the book mentions preregistration only for future studies ✓. §21.8 states
  as settled ("is not a mystery") a cause Chapter 17 says has not been ruled out.
- **Observation:** two Part VIII chapters call a Sionna simulation "a real 5G physical
  layer". GO-16's corrected Theorem 3 needs a class (the ledger calls it a proposal, yet CI
  checks pass).
- **Politics:** Ch. 11 applies the 8.9σ framing result, measured on language models, to
  human voters. An Alaska 2022 statement looked wrong to the agent (not checked; no network).

## 6. What adding a fifteenth volume touches

`docs/books.json` (the volume list; the site bar and menus read it), `docs/index.html:1577`
("all fourteen volumes"), the comment in `docs/assets/js/sitebar.js`, the volume list in 12
volume READMEs, *Geometric AI*'s front matter and Ch. 3 ("fourteen volumes"), Observation's
front matter ("Volume 14", still true), `tools/series-build/build.py` (a config entry),
`.gitmodules` and a `docs/<slug>` submodule, the encyclopedia (`volumes/<repo>.toml`,
`volumes.html`), and `series.js` (its number words already include "Fifteen").

## 7. Encyclopedia exposure

V15, HOME and UNCLEAR candidates sit in 111 chapter files cited by the encyclopedia. Counted
by file this is an upper bound (110 entries for V15 files, 111 for UNCLEAR, 7 for HOME); where
a report gave line ranges, 20 citations in 14 files are confirmed to overlap a candidate's
lines. Ethics Part VI, Chapter 13 and Chapter 19 are cited by no entry. Every move needs the
citation re-anchoring the 2026-11-26 survey used (remap by diff from the pre-move commit).

## 8. Checks on the agents' work

Checked by hand against the sources, all held: Table 5.2's mean recovery (Reasoning); the
98.6% / 74.3% numbers (Methods, Communication); the harm-conservation sentences (Ethics);
Economics Prediction 5 against `EVIDENCE.md`; the Aesthetics registration claim; Conjecture
22.1's group and tag (Ethics); the seal of GE-P-2026-006 (`status: SEALED 2026-08-25`).

The brief had three facts wrong, each corrected by an agent and checked: Conjecture 22.1 no
longer concerns D4; the three Conjecture/Proposal rows attributed to Chapter 20 are
Propositions 29.1-29.3; Prediction 20.6 is registered.

## 9. Recommended order

1. **Rulings S1, S2, S3, S6, S7** (they decide most of the words), then the rest.
2. **The repairs of section 5**, volume by volume. They are independent of Volume 15 and keep
   wrong statements from being carried into it.
3. **Ethics onto the series kit** (markdown chapters; the owner's 2026-10-03 decision to leave
   the .docx), since every later step is then a file move.
4. **The Part VI folds**, one home volume at a time, as merges under the overlap tables (no
   encyclopedia links to repair).
5. **Volume 15**: a kit-built repository, one part per source volume so the exit rule is a
   move back to a known place, with a thematic index across parts; then the V15 moves with a
   one-line pointer left at each old site, the series edits of section 6, and encyclopedia
   re-anchoring.
6. **A second survey pass** over the chapters each report lists as scanned only, before
   anything moves out of them.

## 10. Status after 2026-11-29

The owner, 2026-11-29: "make the updates and addrress S1-S7 as you recommend".

**Decisions S1 to S7** are in [`DECISIONS-S1-S7.md`](DECISIONS-S1-S7.md) and amend `RULES.md`.
Their effect on the tallies of section 1:

- S1 moves Observation's two Paper I rows (report rows 6 and 7, about 2,700 words with their
  surrounding sections) from UNCLEAR to STAY.
- S5 turns these UNCLEAR rows into V15 rows (each statement is now a conjecture): AI
  Conjectures 8.1, 12.1, 17.1, 18.1; Medicine Conjectures 9.1, 11.1, 13.1 (the former parts 2-3
  of Theorem 13.1), 16.1; Ethics Conjecture 21.1 (the former parts 2-3 of Theorem 21.3).
  Ethics Theorem 28.1 stays a theorem, restated as "requires".
- S2, S3, S6 and S7 confirm the readings the reports used; the counts do not change.

**The repairs of section 5** were applied in place, each volume with a record at its root
(`CORRECTIONS-2026-11-29.md`; Ethics `CHANGES-v1.31.md`, with 52 edits to the Word master and
62 ledger rows corrected, pe_lint "CONFORMING at L2" before and after). Every volume's
`series_check` shows no new hard defect and 0 KaTeX failures (Politics keeps its 8 earlier
defects, links to held-back chapters). Beyond section 5, the repairs found and fixed:

- *Reasoning:* Table 5.2 rebuilt from the E2 run (paired t, MAD and flip rate too; Claude has
  the largest t and the smallest MAD, so §5.3's "maximally perturbed" reading is corrected), the
  §13.4.3 table maxima, and a withdrawn D4 statement in Appendix A.
- *The series sentence of rule G5* said "the run records are not published". The executed
  notebooks of the E2 and A1 runs are public in `agi-hpc/benchmarks/`; the clause now says only
  some runs' printed outputs are published (Reasoning, Cognition twice, Communication, and the
  encyclopedia entries that repeat it).
- *Politics:* the Alaska 2022 special election (held-back Ch. 13) said plurality would have
  elected Palin; the official count (Alaska Division of Elections, 2 September 2022) has
  Peltola first in the first round as well.
- *Methods:* a draft aside left in §6.6 ("$-0.3 < -0.5$? No ---").
- *AI:* Figure 18.1's label and the figure kit's anchors follow the relabels.

Items each repair left open are in its record's "Still open" list. The encyclopedia's
citations were re-anchored with `observation-theory-campaigns/encyclopedia/remap_citations.py`
(13 moved, 10 whose cited lines were edited in place and kept their numbers).

Committed and published 2026-11-30 (default branch commit, then site commit): methods e662d03 /
61a892e, ethics v1.31 093d44b / 7f4e616, reasoning 6023e77 / 20f7d94, economics 8bb1f4c /
7e1b1b5, law 786a1a4 / c457c02, cognition 14f6bd2 / 305a6fa, communication 05cdbd7 / 5c98861,
medicine 44f9033 / 12990cb, education 1e749a5 / 01d65c0, politics 42e4a61 / c25fb11, ai
3013c9f / e085915, gastronomy 9ea094f / e16352d, aesthetics a0d0121 / 25f640e, observation
9665b20 / fe87d46. All fourteen re-pinned in erisml-lib in one commit.
