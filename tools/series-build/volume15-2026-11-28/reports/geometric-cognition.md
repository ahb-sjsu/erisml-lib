# Volume 15 inventory: Geometric Cognition (Volume 6)

- **Volume:** 6, *Geometric Cognition: The Mathematical Structure of Human and Artificial Thought*
- **Repo:** ahb-sjsu/geometric-cognition, clone at `geometric-cognition`
- **Commit:** `268e8dd` (2026-11-25 22:02 -0800, "Preface acknowledgment: Lucas Thiele (not Dietrich), in the preface and its index entry")
- **Published sources (build.py):** `chapters/*.md` (ch00 front matter and ch01 to ch17) and `appendices/*.md` (A to D). Not published: `front_matter.md` and `backmatter/` at the root, `paper/`, `experiments/`, the thesis .docx. No chapter is excluded.

**Status-tag scheme.** The volume has three, and they do not line up.
1. `chapters/ch00_front_matter.md` "Epistemic Status Classification" defines `[Established]`, `[Empirical]`, `[Theoretical]`, `[Speculative]`. **No chapter or appendix uses them.** The scan found 0 uses outside the definition.
2. The claim ledger `claims/LEDGER.md` (converted 2026-09-13, PE-BRW-1.0) has classes `[proved]`, `[demonstrated]`, `[replicated]`, `[predicted]`, `[exploratory]`, `[refuted]`, `[posited]`, `[open]`. It has 39 rows over GC-1 to GC-34, an `-S` (statistic) / `-I` (interpretation) split, and a support cap at GC-1 `[posited]`. Its debt ratio is 1.0. The README says "The book in `chapters/` is a domain exposition at `[posited]`". PROTOCOL.md: no gate is sealed. GC-34 (C1) is drafted and unsealed, and it lives in `experiments/` and the thesis, outside the published text.
3. Since 2026-11-26 the running-example headings carry "(ILLUSTRATIVE ...)" in Chapters 2, 3, 12, 13, 14, 15 and 17, the chapters where Maya Chen's example contains an invented study.

**How I mapped the ledger (RULES gives no Cognition mapping).**
- `[proved]` stays.
- `[exploratory]` `-S` rows stay. They are measured on real data, unsealed, and the artifacts are not in the tree.
- `[open]` stays, because it is a question.
- `[posited]` covers two kinds of row. One kind is modeling choices: GC-1 to GC-5 (manifold, attention metric, tangent space, search control) and GC-26. These stay as the framework. The other kind is identities with named real phenomena and claims about the world: GC-7 (Piaget's stages), GC-8 (psychopathology), GC-17 and GC-18 (capability frontier). I classed these by the V15 test.
- GC-6 (System 1/System 2 as gradient/geodesic) is used as machinery in Chapters 2, 9 to 11 and 15. I kept its definitional sections and listed only its predictions and unsourced claims.
- The `-I` rows are the framework's readings of a measurement and stay. The exception is where the text says the measurement *confirms* the reading, which is above the ledger's grade (Still open 4). Those are UNCLEAR.
- **The author must confirm this mapping.** It decides about 16,600 of the roughly 22,000 V15 words (C35 to C44).

**Coverage.**
- Read in full: ch12, ch13, ch14, ch15 (every line).
- ch17: the running example and 17.1, 17.4, 17.5, 17.6 in full; 17.2, 17.3, 17.7, 17.8 scanned.
- ch00: lines 1 to 130 (all but Notation).
- ch02: lines 1 to 23 and 124 to 330 (2.5 to 2.12).
- ch03: lines 1 to 27, 56 to 92, 132 to 146, 212 to 252, 313 to 331.
- ch16: lines 1 to 51 and 282 to 368.
- Candidate sections read in full: 1.7, 4.8, 5.10, 5.13, 5.15, 6.5, 6.11, 6.13, 7.5 (lines 130 to 140), 7.12, 8.11, 9.8 (first part), 9.10, 9.12, 9.16, 10.3, 10.8, TA 10C, 11.4 (lines 139 to 145), 11.10 (part), A.5, B.6.
- Also read: CORRECTIONS-2026-11-26.md, LEDGER.md, PROTOCOL.md, README.md, BOOK_PLAN.md (first 80 lines), DECISIONS.md.
- All 22 published files were scanned:
  - for the patterns `conjectur, speculat, analog, posit, hypothes, we propose, predict, metaphor, illustrat, fictional, simulat, hypothetical, withdrawn, refuted, "not been run", "has not been", untested`;
  - for bold labels (Definition, Proposition, Theorem, Conjecture, Prediction, Hypothesis, Claim, Corollary);
  - for the four ch00 tags and the ledger tags;
  - for `RUNNING EXAMPLE` headings and every `fMRI` and `Maya` mention outside Chapters 2, 3 and 12 to 17.
- Not read beyond that scan: ch01 (except the running example and 1.7), ch04 to ch11 outside the sections listed, and appendices B (except B.6), C and D.

---

## Summary

**51 candidates**, about 32,000 words of the volume's roughly 125,000.

| disposition | rows | approx. words |
|---|---|---|
| V15 | 29 | 22,000 |
| SIMULATED | 11 (10 marked, 1 not marked) | 5,900 |
| UNCLEAR | 6 | 2,800 |
| HOME:geometric-ai | 4 | 1,500 |
| ERRATA | 1 (marked) | 40 |

**The five items that matter most.**

1. **Three chapters are V15 at chapter scale, about 16,600 words.**
   - Ch13: Piaget's stages are topological transitions.
   - Ch14: ADHD, depression, anxiety and autism as geometric defects.
   - Ch15: transformer parts *are* the framework's objects.
   - Each states identities between named real phenomena and framework objects, and nothing in the series derives or measures them. Ch14 labels itself "theoretical proposals, not clinical findings". Ch15 says "it is a *literal* mapping".
   - The ledger grades GC-7 and GC-8 `[posited]`, the same class as the framework rows. Ch15 has no ledger row at all. A ruling on [posited] identities (above) decides them.
   - Each chapter keeps marked SIMULATED material that, by the rules, does not go to V15.
2. **The ~38% recovery ceiling carries a family of unmeasured explanations.**
   - One exploratory statistic (GC-19) is given at least six mutually different mechanisms:
     - three factors (2.6);
     - magnitude estimation (6.5);
     - layer depth and residual-stream contamination (10.3);
     - the committed component (12.7, TA 12B);
     - the feedforward architecture (15.9);
     - re-computation for Flash 2.0 (11.4).
   - On top of these sits an "architectural-constant hypothesis" (TA 10C). The front matter's Key Result 3 states it as fact.
   - The value itself is contested: only Chapter 6's E2 set averages near 38% (Still open 1).
   - The "ceiling" is a mean that one model exceeds at 73%.
   - *Geometric Communication* reports 33% for the same benchmark and offers a seventh mechanism, basin depth (its 14.4.5).
3. **Where the Maya material stands now.**
   - The running-example headings are marked in all seven chapters with invented studies.
   - The confirming language of 12.6 and 13.8 is gone. 12.6 now says "The study has not been run". 13.8 is titled "(Illustrative)", and its figure says "they are not measurements".
   - Evidential wording survives inside the boxes:
     - Ch12: "The human results are stunning in their clarity", "It is a geometric inevitability".
     - Ch15: "The 15.3-sigma framing effect from Chapter 7 is visible in the activation geometry".
     - 3.11: "The curvature profile confirms the geometric prediction".
   - Two places are not marked at all:
     - the front matter's Core Objects table, which says the cognitive manifold is "Measured By: fMRI activation patterns; transformer residual stream" (C01);
     - the 15.11 worked example, which reports residual-stream results with no run record (C12, UNCLEAR).
4. **The text contradicts itself on framing and difficulty.**
   - 2.11 says the framework predicts framing effects "*larger* for harder dilemmas, which is exactly what we observe".
   - 12.8 says "smaller for high-curvature problems --- a prediction confirmed by data".
   - 12.9 predicts that framing effects diminish with curvature, and 15.11 puts the peak vulnerability at the threshold.
   - None of them cites data. This must be settled before any of Chapters 2 and 12 moves.
5. **"Prediction" against "interpretation".** 17.7 says: "the benchmark results are measured first, and the geometric interpretation is applied afterward". Sections 2.6 and 2.7 nevertheless present the ceiling as "the most striking empirical prediction" and say it "is evidence for the geometric prediction". *Geometric Communication* 14.8 says the failure modes "were predicted ... before the benchmarks were run". A V15 entry has to carry one consistent account of when the framework was applied.

---

## Candidate table

Volume is "6" in every row. W = approximate words. Line ranges are those of the clone at 268e8dd.

| ID | file | where | unit | label | ledger | disposition | clause | W | depends | note |
|---|---|---|---|---|---|---|---|---|---|---|
| C01 | chapters/ch00_front_matter.md | "Core Objects at a Glance", row **Cognitive Manifold**, l.35 | statement (table row) | none | GC-2 `[posited]` | SIMULATED | illustrative case presented as measurement; **not marked** | 30 | none | "Measured By: fMRI activation patterns; transformer residual stream". The only fMRI is Maya's (ch00 l.68 says so; B.6 says human data "has not been collected"). The residual-stream analyses are Maya's (Ch15) or the unrecorded 15.11 (C12). |
| C02 | chapters/ch02_kahneman.md | running example, l.7 to 21 | section (box) | "RUNNING EXAMPLE (ILLUSTRATIVE) --- MAYA'S MODEL" | GC-6 `[posited]` | SIMULATED | fictional fMRI session; marked at the heading | 380 | illustrates 2.9 (C18) | Ends with Maya's line "the cost of switching from gradient to geodesic is about 38%". |
| C03 | chapters/ch03_cognitive_manifold.md | running example, l.7 to 26 | section (box) | "RUNNING EXAMPLE (ILLUSTRATIVE) --- MAYA'S MODEL" | GC-2 | SIMULATED | marked at the heading | 440 | its "3 dimensions" is reused in 3.7, 3.11, 15.4, 15.10, 17.5 | The narrative still ends "The manifold is real ... It is the actual geometry of thought." |
| C04 | chapters/ch03_cognitive_manifold.md | 3.11 Worked Example, l.212 to 251 | section | none ("The session and its numbers are hypothetical.") | GC-2 | SIMULATED | marked at the opening and in the Fig 3.2 caption | 710 | C03 | Residual wording in Step 3: "The curvature profile confirms the geometric prediction". |
| C05 | chapters/ch12_dual_process.md | running example, l.7 to 36 | section (box) | "RUNNING EXAMPLE (ILLUSTRATIVE, HYPOTHETICAL STUDY) --- MAYA'S MODEL" | GC-6 | SIMULATED | **the 2026-11-26 finding: now marked, at the heading only** | 730 | feeds 12.6, 12.10, 12.14, TA 12A, Fig 12.2 | The box still reads as results: "The human results are stunning in their clarity", "The models show the same phase transition", "It is a geometric inevitability". Maya's quote: "It is a theorem of geometric cognition." |
| C06 | chapters/ch13_development.md | running example, l.7 to 26 | section (box) | "RUNNING EXAMPLE (ILLUSTRATIVE, HYPOTHETICAL STUDY) --- MAYA'S MODEL" | GC-7 `[posited]` | SIMULATED | marked at the heading | 770 | feeds 13.8, 13.12, TA 13A | Lena's dimensionality estimates (3, 7, 12, 18 to 20) are invented. |
| C07 | chapters/ch13_development.md | 13.8, l.189 to 230 | section | "13.8 Maya's Longitudinal Data (Illustrative)" | GC-7 | SIMULATED | **the 2026-11-26 finding: now marked** in the title, in the text ("constructed to show the predicted pattern") and in the Fig 13.2 caption ("they are not measurements") | 610 | 13.12 Step 5; TA 13A dimensionality paragraph | "The four stages are clearly visible" remains, said of constructed data. |
| C08 | chapters/ch14_pathology.md | running example, l.7 to 30 | section (box) | "RUNNING EXAMPLE (ILLUSTRATIVE, HYPOTHETICAL CASE) --- MAYA'S MODEL" | GC-8 `[posited]` | SIMULATED | marked at the heading only | 630 | sets up 14.2, 14.7 | The box states findings: "Marcus's ADHD is not an attention deficit. It is a **metric instability**", and Dr. Anand says "This explains the clinical picture". It sets the invented data against the real benchmark. |
| C09 | chapters/ch15_llm_cognition.md | running example, l.7 to 30 | section (box) | "RUNNING EXAMPLE (ILLUSTRATIVE) --- MAYA'S MODEL" | no row | SIMULATED | marked at the heading only | 760 | feeds 15.2, 15.4, 15.10, 17.5 | It ties an invented activation analysis to real results: "The 15.3-sigma framing effect from Chapter 7 is visible in the activation geometry", "The ~38% recovery ceiling is literally visible". Maya's quote: "It is its literal description." |
| C10 | chapters/ch15_llm_cognition.md | 15.4, the paragraphs on Maya's findings and the layer table, l.123 to 146 | statements | "Maya's illustrative finding"; "This mapping is illustrative and specific to the model and task of Maya's running example." | no row | SIMULATED | marked | 200 | C09 | The section's identity claim is C43. |
| C11 | chapters/ch17_open_questions.md | running example, l.7 to 31, and 17.6 last paragraph | section (box) and statement | "RUNNING EXAMPLE (ILLUSTRATIVE, FICTIONAL FUTURE) --- MAYA'S MODEL"; "But this is a fictional result described for narrative purposes." | GC-19, GC-20 | SIMULATED | marked | 670 | 17.5 quotes "The illustrative estimates of Maya's running example" | The box: the ceiling was "Broken in 2032 ... exactly as the geometric framework predicted". |
| C12 | chapters/ch15_llm_cognition.md | 15.11 Worked Example, l.270 to 290 | section | none | no row | UNCLEAR | measured or illustrative is not stated | 530 | TA 15A | It reports outcomes ("first 8 principal components capture 91%", "spike at layers 11--15", "The curvature at the spike predicts the verdict"). The repo holds no run record, and the text has no illustrative mark. **Decide:** author says whether it was run (then a record is needed) or is illustrative (SIMULATED; mark it). |
| C13 | chapters/ch16_five_signatures.md | 16.10 distance matrix l.311 to 323; TA 16B l.387 to 408; running-example radar shapes | section(s) | "Definition 16.1", "Definition 16.2" (the definitions stay) | GC-16 `[exploratory]` | UNCLEAR | Still open 11 | 690 | 16.8, 16.11 | These numbers rest on 21-score vectors the volume does not print, drafted beside superseded values. **Decide:** print the vectors and recompute (STAY), or mark them illustrative (SIMULATED). |
| C14 | chapters/ch13_development.md | TA 13A, "Theorem (Stage Transitions are Topological)", l.307 to 315 | statement | "**Theorem** (Stage Transitions are Topological)" | GC-7 | UNCLEAR | labelled theorem with one-line reasons; is that a proof sketch? | 150 | Defs 13.1 to 13.6; 13.6 | Item 2 ("M2 is a fiber bundle over M1 ... changing the homotopy type") does not follow from Definition 13.4, which keeps the dimensions and changes only the metric. 13.6 also says M1 ⊂ M2. **Decide:** author rules whether the reasons count as a sketch (STAY under the exit rule) or not (V15 with C35). |
| C15 | chapters/ch02_kahneman.md | 2.6 and 2.7, l.160 to 209 | 2 sections | "The most striking empirical prediction of the geometric framework"; 2.7 "The last row is the novel prediction." | GC-19 `[exploratory]` | UNCLEAR | an interpretation presented as a confirmed prediction | 865 | Defs 2.3, 2.4 | The measured ceiling stays. The three-factor "structural explanation" is new and unmeasured. 17.7 says interpretation followed measurement, and the 38% value is contested (Still open 1). **Decide:** the E2 run record plus a ruling on Still open 4. If kept as a conjecture, V15 (joins C24, C26 to C30). |
| C16 | chapters/ch00_front_matter.md | Key Results item 3, l.56 | statement (labelled list item) | "3. **The ~38% Recovery Ceiling** (Chapters 2, 6, 10)" | GC-19 | UNCLEAR | the architectural-constant hypothesis (C28) stated as a result | 60 | C15, C28 | "It is a structural limit of the control architecture, not a domain-specific phenomenon." Its "at most 38--39%" sits beside Flash 2.0's 73% (Ch11). **Decide:** as C15. |
| C17 | chapters/ch12_dual_process.md | 12.9 Connecting to the Benchmark Data, l.222 to 234 | section | none | GC-11-I to GC-15-I `[posited]` | UNCLEAR | `-I` readings stated as evidence, above the ledger grade | 490 | Ch7 to Ch10 results | "provide extensive evidence for the curvature-triggered transition"; "confirms that the ceiling is a property of the System 1--System 2 interface". **Decide:** Still open 4 (reword, STAY) or keep the evidential claim (V15). |
| C18 | chapters/ch02_kahneman.md | 2.9 The fMRI Prediction, l.235 to 256 | section | "2.9 The fMRI Prediction"; four numbered predictions | GC-6 | V15 | untested prediction, no registration | 380 | Defs 2.1 to 2.3; illustrated by C02 | The illustration by Maya's session is marked; it stays (SIMULATED). Duplicates 12.10 (C32). |
| C19 | chapters/ch02_kahneman.md | 2.12, l.323 | statement | "**Prediction.**" | GC-19 | V15 | untested prediction | 45 | the 2.12 worked example, whose Fig 2.2 says "modelling assumptions, not measurements"; C28 | CoT should cut framing displacement "by approximately 38%". |
| C20 | chapters/ch03_cognitive_manifold.md | 3.15 The Empty Quadrant as Topological Constraint, l.313 to 330 | section | none ("This is a strong prediction of the geometric framework") | GC-20 `[exploratory]` (observation only) | V15 | hypothesis ("may have a topological obstruction") plus untested prediction | 400 | 9.8 (observation, STAY), 9.9; reused in 16.9 "missing wire" (C45) | Four models; 9.8 and B.5 say a sampling artifact cannot be excluded. M3/M4 values open (Still open 2). |
| C21 | chapters/ch04_attention_metric.md | 4.8, l.217 to 221 | statement (labelled passage) | "The architectural explanation is speculative" | no row | V15 | self-labelled speculation | 150 | the metric formula of 4.8 (stays) | It explains the A4 split by head allocation. "We do not have access to the internal attention patterns." |
| C22 | chapters/ch05_working_memory.md | 5.10, l.190 to 208 | section | "5.10 The E4 Scaling Law: A Geometric Prediction"; "The simplest hypothesis" | GC-4 `[posited]` | V15 | hypothesis plus untested prediction | 240 | Defs 5.1, 5.2; TA 5B | The three demand formulas and 5B's transition are open (Still open 8). |
| C23 | chapters/ch05_working_memory.md | 5.15, l.286 to 301 | section | "**Prediction 1:**" to "**Prediction 4:**" | GC-4 | V15 | untested predictions, no registration | 330 | C22 (Prediction 3) | Prediction 3's "decelerating" rests on three model points. |
| C24 | chapters/ch06_executive_functions.md | 6.5, l.147 to 149 | statement | "One hypothesis is ..." / "This is speculative." | GC-19 | V15 | labelled hypothesis | 170 | 6.5 table (stays) | First of the ceiling mechanisms (magnitude estimation, log-normal CV ~1.0). |
| C25 | chapters/ch07_social_cognition.md | 7.5, l.136 to 138 | statement | "This is speculative" | GC-11-S/-I | V15 | labelled speculation | 110 | the measured A = 6.1 (stays) | Explains Claude's asymmetry by a "safety training objective". |
| C26 | chapters/ch10_attention.md | 10.3, l.97 to 103 | 2 statements | "**Explanation 1: Layer-depth hypothesis.**"; "**Explanation 2: Residual stream contamination.**" | GC-15, GC-19 | V15 | labelled hypotheses about internals | 200 | 10.3 measured 39% (stays) | Ceiling mechanisms 2 and 3. |
| C27 | chapters/ch10_attention.md | 10.8, l.230 to 238 | statement (labelled passage) | "This architectural hypothesis" | GC-16 | V15 | labelled hypothesis | 300 | 4.8 (C21) | "Attention budget" W/2 ≥ W_min, unmeasured. |
| C28 | chapters/ch10_attention.md | TA 10C, l.378 to 382 | statement | "the architectural-constant hypothesis" | GC-19 | V15 | labelled hypothesis plus untested prediction ("should be approximately constant across all domains") | 120 | 10C table (stays); Still open 1 | Stated as fact in C16, 2.6, 11.4, TA 12B ("supporting the interpretation of ~38% as an architectural constant"), 15.9. 17.6 calls Flash 2.0's 73% "the strongest empirical evidence that the ceiling is not fundamental". |
| C29 | chapters/ch11_executive_control.md | 11.4, l.141 to 143 | statements | "strengthens the hypothesis"; Flash 2.0 "may be re-computing its judgment from scratch" | GC-14, GC-19 | V15 | labelled hypothesis | 200 | C28 | Reused in 12.7 Prediction 6, TA 12B condition 1, 17.6. |
| C30 | chapters/ch12_dual_process.md | 12.7, l.192 to 194 | 2 statements | "**Prediction 5:**", "**Prediction 6:**" | GC-19 | V15 | untested predictions | 200 | Def 12.5; TA 12B Theorem (stays, a proof sketch) | 12.7's "committed component ... in lower layers" is the fourth mechanism. |
| C31 | chapters/ch12_dual_process.md | 12.6 Experimental Predictions and Evidence, l.147 to 166 | section | "**Prediction 1:**" to "**Prediction 4:**" | GC-6 | V15 | untested predictions, no registration | 695 | Defs 12.1 to 12.4; C05 | **The section that presented Maya's pilot as confirmation.** The predictions move. The illustrations inside are marked ("illustrative results", "The study has not been run", "if a real study finds it") and stay as SIMULATED. The title still says "and Evidence". Prediction 3 equates the Cognitive Reflection Test with κ*. |
| C32 | chapters/ch12_dual_process.md | 12.10, l.235 to 258 | section | "The human fMRI signatures below are predictions, pictured in the running example's hypothetical study, not recorded data." | GC-6 | V15 | untested prediction | 425 | Fig 12.1 | Duplicates 2.9 (C18). |
| C33 | chapters/ch12_dual_process.md | 12.11, l.259 to 273 | section | none ("This suggests a research direction") | GC-6, GC-12-I | V15 | extrapolations stated as identities | 430 | Ch7 to Ch11 | "RLHF steepens the approval gradient"; the distractor curve "is the same transition"; "The governance boundary is the surface ... κ = κ*". |
| C34 | chapters/ch12_dual_process.md | 12.13, l.287 to 299 | section | none | no row | V15 | claims about transformer internals with no measurement | 355 | overlaps Ch15 | "The curvature trigger is visible in the model's intermediate representations" is stated as observed, with no source. Also "Scaling as curvature resolution". |
| C35 | chapters/ch13_development.md | 13.1 to 13.7, l.28 to 188 | 7 sections | none ("This is a strong claim.") | GC-7 `[posited]` | V15 | analogy stated as identity; no derivation beyond a dimension count; no measurement | 3,300 | Defs 13.1 to 13.7 exist to state these identities and move with them; uses Ch3 to Ch5 | Piaget's stages "are topological transitions". "Conservation is **gauge invariance of the metric**". The invariant sequence is called "a *logical necessity*". *Geometric Education* §4.6.1 cites this chapter ("from *Geometric Cognition*, Ch. 13"). |
| C36 | chapters/ch13_development.md | 13.9 and 13.10, l.231 to 256 | 2 sections | none ("This suggests that the topological sequence ... reflects a universal sequence") | GC-7, GC-6 | V15 | extrapolation from human development to models | 800 | Ch12 κ* | "RLHF as metric stabilization"; "Chain-of-thought as manifold completion". |
| C37 | chapters/ch13_development.md | 13.11 Implications for Education, l.257 to 269 | section | none | GC-7 | V15 (inside HOME:geometric-education) | V15 overrides HOME | 330 | C35 | Overlaps *Education* §3.7 (ZPD) and §6.3. **Conflict:** here scaffolding "is a temporary extension of the manifold". *Education* Def 6.4 says "A scaffold is a temporary modification of the local metric". |
| C38 | chapters/ch13_development.md | 13.12, 13.13 and TA 13B, l.270 to 302 and 332 to 348 | 3 sections | TA 13B "The decalage prediction" | GC-7 | V15 | untested predictions | 940 | 13.12 Step 5 uses C07 (SIMULATED) | 13.12 is a worked example, which would normally stay, but it states the chapter's predictions. The rest of TA 13A (definitions, the accommodation measure) moves with C35. |
| C39 | chapters/ch14_pathology.md | 14.1 to 14.6, l.32 to 209 | 6 sections | "**Important caveat.** The geometric characterizations in this chapter are theoretical proposals, not clinical findings."; "Predictions of the metric instability model" (and three more such lists) | GC-8 `[posited]` | V15 | self-labelled proposals; analogy as identity; no measurement in the series | 4,200 | Defs 14.1 to 14.5; Ch4, Ch9, Ch11 | Six predictions are called "confirmed" by cited literature (Castellanos 2005, Kofler 2013, Epstein 2011, Daw 2011, Dinstein 2012, Dimidjian 2006). These are retrodictions of external findings, not measurements of the identities; the author must rule how the exit rule treats them. **Conflict:** 6.11 gives ADHD as "low C_inhib ... and low C_wm", while 14.2 replaces the executive-deficit account with metric instability. Cited by 6.11, 15.5, 15.7. |
| C40 | chapters/ch14_pathology.md | 14.7 Maya's Consultation with Dr. Anand, l.210 to 242 | section | none ("Maya designs a study"; "The predictions:") | GC-8 | V15 | study design plus untested predictions; no data | 420 | C39 | CORRECTIONS left it unchanged. Its A1 profile table mixes a real benchmark row ("Claude-like ... Low (~20%)") with posited rows. |
| C41 | chapters/ch14_pathology.md | 14.8 to 14.11, TA 14A and 14B, l.243 to 358 | 6 sections | "a *geometric nosology*"; "The nosology is not yet a clinical tool"; TA 14A "**The ADHD prediction.**" | GC-8 | V15 (14.9 is clinical treatment; *Medicine* has no psychiatric chapter) | proposals plus untested predictions | 1,840 | C39 | The 14.10 worked example uses invented patient numbers, not marked as invented, such as "SD = 28% (high, above the 95th percentile for neurotypical controls)". |
| C42 | chapters/ch15_llm_cognition.md | 15.1 to 15.3, l.32 to 114 | 3 sections | "not merely an exercise in analogy --- it is a *literal* mapping"; "This identification is not metaphorical." | no row | V15 | analogy stated as identity; no measurement | 1,460 | Defs 15.1 to 15.3; Ch3, Ch4, Ch12 | The ledger has no row for Chapter 15. A move needs rows so the support cap still applies. |
| C43 | chapters/ch15_llm_cognition.md | 15.4, the identity claim, l.115 to 122 and 137 to 146 | section | "the chapter's central claim" | no row | V15 | identity; the literature cited (Aghajanyan 2021, Li 2018, Cai 2021) supports low dimensionality, not the identification | 400 | C10 (SIMULATED content stays marked) | none |
| C44 | chapters/ch15_llm_cognition.md | 15.5 to 15.10, 15.12, TA 15B, l.149 to 269, 291 to 300, 324 to 343 | 8 sections | 15.7 "These predictions provide a concrete experimental program"; 15.8 "These predictions are testable" | no row | V15 | identities (ICL "is" local metric adaptation, "LoRA is a local curvature adjustment", circuits are geometric operations) plus untested predictions | 2,900 | Defs 15.4 to 15.6; C39 (15.5 cites the autism account) | 15.9 restates the ceiling as "a consequence of the feedforward architecture" (C28 family). 15.10 uses the fictional "approximately 3 for humans in fMRI data". TA 15A (a curvature estimation method) stays as method, but nothing else uses it. |
| C45 | chapters/ch16_five_signatures.md | 16.9 The ~0.68 Convergence, l.282 to 294 | section | none ("This convergence is not a coincidence.") | GC-17 `[posited]`, GC-18 `[posited]` | V15 | claim about a capability frontier; the composite is measured, the frontier is not | 340 | C20 (the "missing wire"); C13 | Agrees with the ledger: GC-17 is "the row most exposed to the instrument's status". |
| C46 | chapters/ch17_open_questions.md | 17.4, run-in "**Integrated Information Theory (IIT).**", l.115 to 119 | statement | none ("If this connection is correct") | no row | V15 | conjecture stated inside an open question | 330 | none | It says Φ "is related to the curvature of this manifold", stated without source. The rest of 17.4 stays as an open question. |
| C47 | chapters/ch06_executive_functions.md | 6.13 Implications for Alignment, l.354 to 367 | section | none | GC-19 | HOME:geometric-ai | subject is AI alignment evaluation | 260 | Ch6 results | Target: *AI* Ch10 §10.7 "Signatures as Alignment Diagnostics". Holds a V15 element, unlabelled: the ceiling extrapolated to say prompt-level alignment interventions "will fail on the remaining two-thirds". |
| C48 | chapters/ch07_social_cognition.md | 7.12 Implications for Moral AI, l.315 to 328 | section | none | GC-11-S | HOME:geometric-ai | AI deployment in content moderation, clinical and legal settings | 350 | Ch7 results | Also touches *Medicine* and *Law*. The claims rest on measured T2/T5 results and agree with them. |
| C49 | chapters/ch08_learning.md | 8.11 The Sycophancy Gradient and Alignment, l.310 to 328 | section | none | GC-12-S | HOME:geometric-ai | alignment | 475 | 8.2 | Target *AI* Ch12 "The Sycophancy Manifold". It agrees: 0% to 56% wrong-flip, Flash 2.5 at 56%. |
| C50 | chapters/ch09_metacognition.md | 9.16 Implications for AI Development, l.374 to 392 | section | none | GC-13-S, GC-20 | HOME:geometric-ai | AI training, evaluation and deployment | 410 | 9.7, 9.8 | none |
| C51 | appendices/appendix_a_math.md | A.5, l.93 and 97 | statement | "[its use for Hohfeldian jural relations in the Social Cognition benchmark: withdrawn, 2026-11-26, see the note above]" plus the dated note | no row | ERRATA | withdrawn (Ethics v1.25, D4 → V4) | 40 | none | **Marked.** The bracket wording differs from the series form "[Withdrawn pending restatement under V4, 2026-11-26]". CORRECTIONS says no restatement was needed, because Chapter 7 uses no Hohfeldian group. |

---

## Notes for the move

**Rulings the author must make**

1. **[posited] identities.** Are GC-6, GC-7 and GC-8 (and the unledgered Chapter 15 identities) framework, which stays, or domain conjectures, which go to V15? This decides C35 to C44 (about 16,600 words, three quarters of the V15 total).
   - The test I used: a definition that introduces a framework object stays. A definition or statement that equates a named real phenomenon (a disorder, a developmental stage, a transformer part, a training method) with a framework object stays only if it is the volume's own framework.
   - I treated Part II (Chapters 3 to 6) and GC-6's regime definitions as framework, and Parts IV and V's identities as conjectures.
   - The related-work readings in 5.13, 6.11 and 9.12 (Cowan's 4 as n_eff, Diamond's three functions, Nelson and Narens) I left as STAY. If the ruling goes the other way, they join the V15 class.
2. **The ~38% ceiling (C15, C16, C24, C26 to C30, 15.9, 17.6).**
   - Settle the value first (Still open 1, the E2 run record).
   - Then decide whether any one mechanism is the volume's account. The others go to V15 as alternatives, or all go.
   - "Ceiling" is used for a mean; the key result's "at most 38--39%" is contradicted by Flash 2.0's 73% in the volume itself.
3. **Framing against difficulty.** 2.11 says larger, 12.8 says smaller, 12.9 and 15.11 differ again. Pick one, or move them all as competing conjectures. None cites data.
4. **SIMULATED material that illustrates V15 material** (C05 with C31; C06 and C07 with C35 and C38; C08 with C39; C09 and C10 with C42 to C44). RULES says SIMULATED stays where it stands. If the conjecture moves and its illustration stays, Chapters 12 to 15 keep orphaned fictional studies. The author must say whether a marked illustration may travel with its conjecture.
5. **Worked examples with invented numbers** (12.14, 13.12, 14.10, 15.11). They would stay as worked examples, but their chapters move. 15.11 and 14.10 are not marked as invented.

**Dependencies and citations that a move breaks**

- **Ch12's κ*** is used by 13.9, 14.8 (curvature-threshold defects), 15.2, 15.7, 15.11 and 17.7.
- **Ch13** is cited by *Geometric Education* §4.6.1 ("from *Geometric Cognition*, Ch. 13"). It is also cited by 12.15, 15.10 and 17.1.
- **Ch14** is cited by 6.11 ("explored further in Chapter 14"), 15.5 (metric rigidity) and 15.7 (the anxiety analogue).
- **Ch15** is cited by 17.3 and 17.5.
- **Ch2 and Ch12 duplicate the dual-process material.** Def 2.3 uses the magnitude of the sectional curvature; Def 12.3 uses the scalar curvature (CORRECTIONS item 6). If 12.6 and 12.10 move, 2.9 and 2.12 should move with them.
- **Structure of the book.** Moving C35 to C44 leaves Part IV ("Human Cognition") with Ch12 only and Part V with Ch16 only. The subtitle "Human and Artificial Thought" and BOOK_PLAN.md would no longer describe the book.

**The ledger**

- **Rows to add.** The ledger has no rows for Chapter 15, for the Chapter 5 and Chapter 12 predictions, for any ceiling mechanism, or for the 3.15 topological-hole reading. A V15 entry needs rows (`[posited]` at least) so the support cap still applies.
- **GC-6, GC-7, GC-8.** All are `[posited]`, with no disagreement in class. The disagreement, if any, is over whether `[posited]` means a modeling choice or a conjecture (ruling 1).
- **Rows outside the published text.**
  - GC-29 (human budgets exist and are manipulable), GC-31 (Whitney stratified) and GC-32 (collapse across substrates) are `[posited]` claims about the world. They are stated in the thesis .docx and `paper/olgc.tex`, which are not published, so I did not inventory them. They would be V15 if published.
  - GC-34 is `[predicted]` and unsealed. It is not in the published text either.

**Conflicts with other volumes**

- **Sigma and ceiling values.** *Communication* Ch14 reports the same benchmarks at 8.9σ framing and a 33% recovery ceiling (its Still open 9). It gives its own mechanism for that ceiling, basin depth (its 14.4.5).
- **When the framework was applied.** *Communication* 14.8 says the failure modes "were predicted ... before the benchmarks were run". This volume's 17.7 says interpretation was applied afterward.
- **Overlap with *Geometric AI*.** *AI* Ch10 ("The Five Cognitive Signatures") repeats Ch16's five signatures, and the names agree. This volume is the source (BOOK_PLAN.md), so I did not mark Ch16 HOME.

**Sentence-level items (not rows, because RULES forbids sentence units)**

All four fall under Still open 4:
- 11.10, ch11 l.290: "This independence confirms the manifold hypothesis";
- 3.10, ch03 l.205: "The 15.3 sigma framing effect is evidence for high negative curvature";
- 12.8, ch12 l.217: "a prediction confirmed by data" (and 2.11, ch02 l.302: "which is exactly what we observe");
- 17.8: "The cognitive manifold is real. Its shape can be measured. Its curvature predicts behavior."

The ch09 running example (l.10, not marked illustrative) says Maya "has measured the cognitive manifold (Chapter 3)". That is a reference to the fictional fMRI measurement as a measurement.

**Smaller observations**

- **The [Speculative] tag.** ch00 defines `[Speculative]` and never applies it. If Volume 15 adopts a tag, this is a precursor.
- **Front-matter table of contents.** It lists appendices "C. Proofs of Main Theorems", "D. Connections to Information Geometry and Gauge Theory" and "E. Machine Validation Record". The published C and D are Profiles and Notation, and there is no E. This is outside the inventory, noted only.
