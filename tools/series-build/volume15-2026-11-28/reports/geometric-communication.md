# Volume 15 inventory: Geometric Communication (Volume 7)

- **Volume:** 7, *Geometric Communication: Language, Signal, and the Topology of Meaning*
- **Repo:** ahb-sjsu/geometric-communication, clone at `geometric-communication`
- **Commit:** `22f0bb0` (2026-11-25 21:50 -0800, "Build kit synced with erisml-lib (series build of 2026-11-26/27)")
- **Published sources (build.py):**
  - `manuscript/part_i` to `part_vii` and `manuscript/appendices` (`*.md`), with `exclude: ["ch17_*.md"]`.
  - **Chapter 17 (`part_vii/ch17_feedback.md`) is not published.** It is held back because the proof of Proposition 17.1(i) has a gap.
  - Also not published: `manuscript/front_matter.md`, `manuscript/backmatter/`, `OUTLINE.md`.

**Status-tag scheme.**
- **No claim ledger.** The cross-volume repair S1 says "This volume keeps no claim ledger".
- **README status (2026-07-14):** "posited framework --- speculative theory awaiting instruments ... No communication-domain instrument has been evaluated by the series' admission filter (xbse)". So the whole volume is self-classed as posited.
- **In-text labels:** Definition (79), Proposition (34), Theorem (16), Corollary (2), Finding I to V (Ch7), Consequence 1 to 5 (Ch13), and **Conjecture 17.1, 17.2** (both in the held-back Ch17).
- **Repair marks:** dated "> **Note (2026-11-26)**" boxes, "[Withdrawn pending restatement under V4, 2026-11-26]" brackets, "its figures are unverified" on two Ch10 tables, and Proposition 4.3 relabelled "a prediction".
- There is no [speculative]/[established]-type tag.
- **Disposition test.** With no ledger, I separated the posited framework from V15 by the three V15 conditions. The framework stays: the product manifold M = S × P × C, the communication gauge group, the fibre bundle and connection of Ch3 and Ch13, and the failure taxonomy. Measured results stay: Ch5 to Ch9 and Ch11 to Ch14 (unsealed, no run records in the repo, as CORRECTIONS says).

**Coverage.**
- Read in full: ch13 (lines 1 to 528, all) and ch17 (lines 1 to 321, all).
- Candidate parts read in full:
  - ch02 l.1 to 57 and 251 to 275;
  - ch04 l.645 to 655 (Prop 4.3);
  - ch07 l.202 to 215, 256 to 266, 302 to 343;
  - ch08 l.463 to 480;
  - ch09 l.223 to 300 (9.6);
  - ch10 l.190 to 262, 294 to 322, 338 to 370, 430 to 436;
  - ch11 l.367 to 400 (11.5.4 to 11.5.6);
  - ch12 l.260 to 420 (12.4 to 12.6);
  - ch14 l.182 to 237 (14.4) and 347 to 400 (14.7, 14.8);
  - ch15 l.293 to 330 (15.7);
  - ch16 l.1 to 27 and 114 to 300 (16.5 to 16.10);
  - ch18 l.235 to 248 and 305 to 335;
  - appendix A.7; appendix D l.44.
- Also read: CORRECTIONS-2026-11-26.md (all), README.md, DECISIONS.md. For the conflicts I read: *Geometric Ethics* (v1.30 HTML) Ch17 (results list, Results 1 to 4 text), Ch24 (Euthyphro passage), Ch8 (semantic-gate passage); *Education* §4.6.1 and §6.3 (for Vol 6); *AI* Ch10 and Ch12 headings.
- All 22 files in the published dirs, plus ch17, were scanned:
  - for `conjectur, speculat, analog, posit, hypothes, we propose, predict, metaphor, illustrat, fictional, simulat, hypothetical, withdrawn, refuted, falsif, "not been", untested, "open problem", "is a gauge", unverified`;
  - for "the framework predicts", "we predict", "universal", "has not been (checked|tested)";
  - for bold labels (Definition, Proposition, Theorem, Conjecture, Prediction, Finding, Consequence, Claim);
  - for every "Withdrawn" bracket.
- Not read beyond that scan: ch01, ch03, ch05, ch06, the rest of ch04, ch07 to ch12, ch14, ch16 (16.1 to 16.4 only scanned), ch18 (outside the parts listed), and appendices B and C.

---

## Summary

**38 candidates**, about 12,700 words of the volume's roughly 148,000. Of these, 5,500 are in the held-back Chapter 17 and 7,200 are in published text.

| disposition | rows | approx. words | of which not published (Ch17) |
|---|---|---|---|
| V15 | 21 | 9,600 | 6 rows, 5,180 |
| UNCLEAR | 10 | 1,900 | 1 row, 250 |
| ERRATA | 7 (all marked) | 1,200 | 1 row, 90 |
| SIMULATED | 0 | 0 | none |
| HOME | 0 separate rows (two V15 rows sit inside HOME overlaps: M23 Ethics, M24 AI) | none | none |

**SIMULATED.** CORRECTIONS says "No fictional characters or invented studies were found in this volume". I found none either. Three UNCLEAR rows (M08, M09, M10) would become SIMULATED if the author rules their figures illustrative.

**The five items that matter most.**

1. **Held-back Chapter 17 is almost all V15 (about 5,200 of its 6,200 words).**
   - It holds Conjecture 17.1 ("Discrete Gauge Hypothesis") and Conjecture 17.2 ("Discrete Phase Hypothesis").
   - It holds five "lessons" that extrapolate from communication to all cognitive domains and to the parent theory.
   - It also holds one UNCLEAR proposition (17.1, the proof gap that keeps the chapter offline), one derived proposition that stays (17.2) and one withdrawn paragraph.
   - It is unpublished and no published chapter now cites it (corrections C17 and 24), so it is the cheapest move in the volume.
2. **Published text repeats Ch17's claims.**
   - 16.9 "The Universality Argument" (convergent evolution of communicative geometry, including "extraterrestrial") and 15.7 "The Broadest Claim" (communication suffers the worst irrecoverability of any domain) restate Ch17 Lessons 3 and 4 in published chapters.
   - If Ch17 moves alone, the published book keeps as argument what the held-back chapter states as a conjecture.
3. **Ch11 §§11.5.4 to 11.5.6 read a classifier-transfer result as the ontology of morality.**
   - They say: "It is not a cultural construction ... a geometric feature of moral space itself", that it resolves Euthyphro ("evidence for relational objectivity"), and that it opens a route to alignment ("the invariant moral geometry that any sufficiently sophisticated agent will converge upon").
   - All three are V15 and conflict with *Geometric Ethics*:
     - Ethics Ch17 Result 2: "Moral Content Transfer Fails".
     - Ethics Ch17 Result 4: "Representations Are Not Language-Invariant (98.8%)", against this volume's 0.0% language probe.
     - Ethics says the binary result "measures an embedding model built to be language-agnostic, so the instrument may supply the invariance".
     - Ethics Ch24 labels its own Euthyphro reading "domain analogies, not settled theological or philosophical findings".
4. **Several measured-or-illustrative cases have no run record, and other claims lean on them.**
   - The cuneiform tables of 10.3.4 and 10.4.3 are marked "unverified".
   - The 9.6.6 ablation gives no numbers but "confirm[s] the superadditive hypothesis".
   - The first gate table of 12.4.2 is not in the source, and its p < 10^-12 is impossible.
   - The F1 = 1.00 of 12.4.1 conflicts with Table 11.2 (0.61 to 0.78).
   - All are UNCLEAR. Each could become SIMULATED or ERRATA. 13.6.2 Consequence 3, 12.4.4 and 16.4 ("The gain from hierarchical geometry is substantial") rest on them.
5. **The D4 withdrawal is fully marked (ERRATA), with two defects.**
   - The heading of §13.3.2 reads "The Dihedral Group $D_4$ (Withdrawn) (Withdrawn)".
   - §10.6.3 still says "The 100% deontic transfer result for Hohfeldian correlative symmetry ... transport with zero holonomy across languages". This is the conflation that correction 3 says was repaired everywhere; Chapter 10 was not in its list.

---

## Candidate table

Volume is "7" in every row. W = approximate words. "(np)" = in held-back Ch17, not published.

| ID | file | where | unit | label | ledger | disposition | clause | W | depends | note |
|---|---|---|---|---|---|---|---|---|---|---|
| M01 | manuscript/part_v/ch12_temporal_invariance.md | 12.4.4, "Geometric explanation", l.338 | statement | "[Withdrawn pending restatement under $V_4$, 2026-11-26.]" | no ledger | ERRATA | withdrawn (D4 → V4) | 50 | the dated note at 12.4.3 | **Marked.** The rest of the paragraph ("Geometric invariance theory predicts that the most symmetric structures are the most robust ...") rests on the withdrawn sentence and is not marked. |
| M02 | manuscript/part_v/ch13_gauge_theory.md | Def 13.8 and Thm 13.1 (l.194 to 219); the uniqueness paragraph (l.234); the non-commuting-gates remark (l.295); the D4 prediction (l.363); Prop 13.3 (l.406 to 414); Thm 13.4(iii) (l.481) | 6 statements | "[Withdrawn pending restatement under $V_4$, 2026-11-26 ...]" at each | no ledger | ERRATA | withdrawn | 780 | the dated note at 13.3 | **Marked.** The heading reads "13.3.2 The Dihedral Group $D_4$ (Withdrawn) (Withdrawn)". Restating Prop 13.3 "needs real mathematics" (CORRECTIONS), see M14. |
| M03 | manuscript/part_v/ch13_gauge_theory.md | 13.3.3 Finding 2 (l.228); Thm 13.3 Evidence (ii) (l.~318) | statements | "The experimental results falsified this prediction"; "Falsification of SU(2)" | no ledger | ERRATA | refuted (SU(2) gauge group) | 100 | none | **Marked as falsified.** It is already a record of loss. *Ethics* also records SU(2) as refuted. |
| M04 | manuscript/part_vii/ch16_rosetta.md | 16.5.2 dated note, l.126 | statement (note) | "That statement is withdrawn" | no ledger (Ethics GE-D4-MEASURED) | ERRATA | withdrawn | 110 | none | **Marked.** The withdrawn sentence was replaced by the note. |
| M05 | manuscript/appendices/appendix_a_math.md | A.7, "Communication interpretation", l.141 | statement | "*Communication interpretation* [Withdrawn pending restatement under $V_4$, 2026-11-26]" | no ledger | ERRATA | withdrawn | 80 | none | **Marked.** Def A.20 (D4 as group theory) stays. |
| M06 | manuscript/appendices/appendix_d_notation.md | l.44 | statement (table row) | "withdrawn as the Hohfeldian symmetry (2026-11-26)" | no ledger | ERRATA | withdrawn | 15 | none | **Marked.** |
| M07 | manuscript/part_vii/ch17_feedback.md (np) | 17.1.4, l.66 | statement | "[Withdrawn pending restatement under $V_4$, 2026-11-26: in the abelian group $V_4$ the product of gate elements around a closed face is always trivial.]" | no ledger | ERRATA | withdrawn | 90 | none | **Marked.** Not published. |
| M08 | manuscript/part_iv/ch10_translation.md | 10.3.4, table and F-test, l.202 to 212 | statement (table) | "its figures are unverified" | no ledger | UNCLEAR | measured or illustrative not decided | 305 | Def 10.7 | No run record. The return leg needs an English-to-Akkadian model that Ch9 does not describe (Still open 8). Cited as demonstrated in 13.6.2 Consequence 3 (M15). **Decide:** run record (STAY) or mark illustrative (SIMULATED). |
| M09 | manuscript/part_iv/ch10_translation.md | 10.4.3, table, l.251 to 262 | statement (table) | "its figures are unverified" | no ledger | UNCLEAR | as M08 | 217 | M08, 9.6 | Its columns do not match 10.3.4. It still ends "This is exactly what the geometric theory predicts". |
| M10 | manuscript/part_iv/ch09_cuneiform.md | 9.6.6 Results, l.276 to 291 | section | footnote [^2]: "we report the qualitative trends ... rather than final numbers" | no ledger | UNCLEAR | a quantitative claim ("superadditive") with no numbers | 217 | 9.6.1 | "confirming the superadditive hypothesis". Prop 4.3 was relabelled a prediction for the same reason. **Decide:** print the four scores from `deep_past_v2.ipynb` (STAY), or relabel it a prediction (V15). 16.4 and 17.2.2 rest on it. |
| M11 | manuscript/part_v/ch12_temporal_invariance.md | 12.4.1 Perfect Invariance on the Primary Axis, l.262 to 273 | section | none | no ledger | UNCLEAR | measured value in conflict | 177 | Table 11.2 | F1 = 1.00, against Table 11.2's 0.61 to 0.78 (Still open 1). *Ethics* Ch17 Result 1 reports 100% with the caveat that "the instrument may supply the invariance". The "flat direction ... R(X,Y)Z = 0" inference rests on it. **Decide:** the Table 11.2 run record. If 1.00 is wrong, ERRATA. |
| M12 | manuscript/part_v/ch12_temporal_invariance.md | 12.4.2, first gate table and "binomial test p < 10^-12", l.280 to 291 | statement (table) | none | no ledger | UNCLEAR | source not found | 200 | SQND Protocol 1 | Still open 7: the rows are not in SQND v4.1, and one level of a 220-evaluation protocol cannot give 10^-12. The second table matches *Ethics* v1.25. |
| M13 | manuscript/part_v/ch12_temporal_invariance.md | 12.5.4, l.381 to 392 | section | none | no ledger | UNCLEAR | measured value in conflict | 162 | 11.3.1 | "It is an empirical finding, measured by the adversarial disentanglement (0.0% language probe accuracy)". *Ethics* Ch17 Result 4 reports 98.8% (Still open 3). |
| M14 | manuscript/part_v/ch13_gauge_theory.md | 13.5.4 Holonomy as Communicative Path Dependence, l.420 to 433 | section | "**The introspective confirmation.**" | no ledger | UNCLEAR | reading has no derivation since the withdrawal | 254 | 13.5.3 (measured, stays); M02 | It says "The curvature is that of the continuous connection". The volume defines or derives no such connection now that Prop 13.3 is withdrawn. An LLM's self-report serves as "confirmation". **Decide:** author restates Prop 13.3 (STAY) or the reading goes to V15. *Ethics* Ch8 attributes order effects to "curvature of the continuous connection", which agrees. |
| M15 | manuscript/part_v/ch13_gauge_theory.md | 13.6.2, Consequence 3, l.465 | statement | "**Consequence 3: Misunderstanding has geometry.**" | no ledger | UNCLEAR | rests on M08 | 120 | M08 | "The cuneiform results of Chapter 10 demonstrated this for translation (... F = 142.7, p < 10^-80)". |
| M16 | manuscript/part_vii/ch17_feedback.md (np) | Prop 17.1 (Hyperbolic Default), l.~113 to 121 | statement | "**Proposition 17.1** (Hyperbolic Default)"; "[Proof of part (i) incomplete, 2026-11-26 ...]" | no ledger | UNCLEAR | mathematical claim with a proof gap | 250 | Ch5 Theorem 5.2, Section 5.3; Sarkar (2011) | **The reason Ch17 is held back.** **Decide:** a proof (STAY, home Ch5) or a counterexample (ERRATA). Part (ii) does not need O(log b) dimensions (Still open 4). |
| M17 | manuscript/part_vii/ch18_open_questions.md | 18.7.1 What We Know, item 5, l.~315 | statement (list item) | none | no ledger | UNCLEAR | stated as known, above the evidence | 30 | Def 13.9; Ch11, Ch12 | "is measurable, discrete ($V_4$), and preserved across languages and centuries". V4 is "posited" (Def 13.9, 16.5.2), and preservation is contested (M11, M13). 18.7.3 calls the list "empirical claims". **Decide:** Still open 1 and 3, then reword (STAY) or move (V15). |
| M18 | manuscript/part_ii/ch04_three_geometries.md | Proposition 4.3, l.647 to 653 | statement | "**Proposition 4.3** (Complementarity of Geometric Features)"; "The proposition is a prediction" | no ledger | V15 | untested prediction, no registration | 250 | Ch8 data exist | 4.4 calls it "The central claim of this chapter". Ch16 Premise 2 uses it. Exit rule: printing the four accuracies would return it home. |
| M19 | manuscript/part_iii/ch08_birdsong.md | 8.7.2 Evidence for a Universal Acoustic Feature Space, l.463 to 472 | section | "evidence --- not proof, but evidence --- for a **universal acoustic feature space**" | no ledger | V15 | extrapolation from two systems to all | 140 | Ch7, Ch8 results | "These assumptions hold for every known biological acoustic communication system". |
| M20 | manuscript/part_iv/ch10_translation.md | 10.6.2 Untranslatability as High Curvature, l.338 to 361, less Prop 10.4 | section | none | no ledger | V15 | analogy stated as identity; no measurement | 470 | Prop 10.4 (a derivation; stays); C (content manifold) | Schadenfreude, saudade and giri "sit at a point of high curvature". "This matches linguistic intuition." |
| M21 | manuscript/part_iv/ch10_translation.md | 10.8.4 To the Series, l.432 | statement | "the general principle of parallel transport" | no ledger | V15 | universal claim; no derivation | 40 | none | "any process that carries structured information between coordinate systems is parallel transport". CORRECTIONS C7 says this principle "has no source in the series and is kept as this volume's statement", yet the sentence now carries "(*Geometric Ethics*, Section 4.6 and Ch. 10)" beside it. |
| M22 | manuscript/part_v/ch11_cross_lingual.md | 11.5.4 What This Means for Communication, l.367 to 376 | section | none | no ledger | V15 | ontological reading of a measurement; not measured | 280 | 11.3 (measured, stays) | "It is not a cultural construction ... It is a geometric feature of moral space itself." Conflicts with 11.6.1 (its own limitations: "consistent with a *grammar*") and with *Ethics* §17.3 and §17.7. |
| M23 | manuscript/part_v/ch11_cross_lingual.md | 11.5.5 Resolving Euthyphro, l.377 to 386 | section | none ("suggests a resolution") | no ledger | V15 (inside HOME:geometric-ethics) | V15 overrides HOME | 305 | 11.3 | Ethics' domain (metaethics). **Conflict of status:** here "The 44.5% F1 is evidence for relational objectivity", while *Ethics* Ch24 calls "the Euthyphro dilemma as gauge ambiguity" a domain analogy, "not settled". |
| M24 | manuscript/part_v/ch11_cross_lingual.md | 11.5.6 Implications for AI Alignment, l.387 to 398 | section | "the engineering proposal" | no ledger | V15 (inside HOME:geometric-ai) | conjecture ("any sufficiently sophisticated agent will converge upon") | 285 | 11.3 to 11.4 | "The expanded eleven-language study reinforces this point". *Ethics* reports Bond F1 0.05 to 0.14, "at chance", for the same named transfers (Still open 1). Target *AI* volume: Part IV, alignment. |
| M25 | manuscript/part_v/ch12_temporal_invariance.md | 12.4.4, "Evolutionary explanation", l.334 to 336 | statement | "We propose two complementary explanations" | no ledger | V15 | labelled proposal about evolution; no measurement | 110 | M11 (the 1.00) | "may reflect its deep roots ... perhaps predating *Homo sapiens*". |
| M26 | manuscript/part_v/ch13_gauge_theory.md | 13.4.3 Phase Transitions and Gate Reliability, l.325 to 344 | section | none ("This is the discrete analogue of the Higgs mechanism.") | no ledger | V15 | analogy stated as identity; evidence is an introspective quote; no numbers | 244 | Def 13.11 (a framework definition, moves with it) | "moral temperature", "spontaneously broken". |
| M27 | manuscript/part_v/ch13_gauge_theory.md | 13.6.2, Consequence 4, l.467 | statement | "**Consequence 4: The gauge group constrains the possible misunderstandings.**" | no ledger | V15 | untested prediction ("this limitation is empirically testable") | 110 | Def 13.9 | Consequences 1, 2 and 5 stay (framework or measured). Consequence 3 is M15. |
| M28 | manuscript/part_v/ch13_gauge_theory.md | 13.7.1 Extending the Gauge Framework, l.491 to 496 | subsection | none ("the $V_4$ structure may apply") | no ledger | V15 | extrapolation to emotive and cetacean communication | 130 | 13.1 to 13.3 | 13.7.3 (limitations) stays. |
| M29 | manuscript/part_vi/ch14_failure_modes.md | 14.4 Mode 3: Local Minima --- Misunderstanding Equilibria, l.182 to 237 | section | none ("the Measuring AGI benchmarks do not directly test for local minima"; "suggestive evidence") | no ledger | V15 | untested failure mode; claims about human misunderstanding | 1,020 | Def 14.2 (framework); 14.7.3 | 14.4.5 reads the 33% recovery as "a distribution of basin depths". **Cross-volume conflict:** *Cognition* explains the same ceiling by six other mechanisms and puts it at 38% (Still open 9). |
| M30 | manuscript/part_vi/ch15_scalar_irrecoverability.md | 15.7 The Broadest Claim, l.293 to 302 | section | "15.7 The Broadest Claim" | no ledger | V15 | cross-domain comparison; no measurement | 290 | Theorem 15.1 (stays) | "communication is the domain where scalar irrecoverability inflicts the greatest damage". It duplicates Ch17 Lesson 4 (M35). "The communication manifold is real." |
| M31 | manuscript/part_vii/ch16_rosetta.md | 16.9 The Universality Argument, l.244 to 280 | section | none ("The evidence favours the former"; "if the arguments above are correct") | no ledger | V15 | universality and convergent evolution; extrapolation | 590 | Ch7 to Ch13 | "Any communication system --- biological, artificial, or extraterrestrial --- ... will ... converge on the same geometric structures". The table has "(not tested)" cells. It duplicates Ch17 Lesson 3 (M34). |
| M32 | manuscript/part_vii/ch18_open_questions.md | 18.5.4 Is There a Universal Bound?, l.239 to 243 | statement | none ("If there is a universal bound, it likely depends on ...") | no ledger | V15 | conjecture inside an open question | 130 | none | "an upper bound of ~40 independent features per second of speech". The rest of 18.5.4 stays. |
| M33 | manuscript/part_vii/ch17_feedback.md (np) | 17.1 Lesson 1 (17.1.1 to 17.1.4), l.18 to 75, less M07 | section | "**Conjecture 17.1** (Discrete Gauge Hypothesis)"; "This conjecture is not proved." | no ledger | V15 | labelled conjecture | 1,050 | Ch13 | Holds the "Expecting me to" gate: "so that it selects the normative state categorically is a prediction". It proposes work for *Geometric Reasoning*. |
| M34 | manuscript/part_vii/ch17_feedback.md (np) | 17.2 Lesson 2, l.76 to 127, less Prop 17.1 (M16) | section | footnote [^1]: "We state the stronger claim as a motivated conjecture rather than a theorem." | no ledger | V15 | labelled conjecture | 800 | Ch5, Ch9 | **Body and footnote disagree.** The body says "the sign of the curvature is not empirical. It is a theorem." The same claim appears unlabelled in Ch2 §2.7 ("the semantic manifold must have negative curvature"). |
| M35 | manuscript/part_vii/ch17_feedback.md (np) | 17.3 Lesson 3, l.128 to 181 | section | none ("If this is correct") | no ledger | V15 | universality claims ("not accidents of evolution"; "biologically universal") | 1,000 | Ch7, Ch8 | It duplicates 16.9 (M31). The functional-requirements table is "preliminary and incomplete". |
| M36 | manuscript/part_vii/ch17_feedback.md (np) | 17.4 Lesson 4, l.182 to 256, less Prop 17.2 | section | none | no ledger | V15 | cross-domain severity claims; GDP/QALY/BLEU fibre estimates unmeasured | 1,250 | Ch15 | Prop 17.2 (a rank-nullity proof) stays; its home is Ch15 (Theorem 15.2; Still open 11). Def 17.1 moves with the lesson. It duplicates 15.7 (M30). |
| M37 | manuscript/part_vii/ch17_feedback.md (np) | 17.5 Lesson 5, l.257 to 288 | section | "**Conjecture 17.2** (Discrete Phase Hypothesis)" | no ledger | V15 | labelled conjecture | 550 | Ch13, Ch14 | It would "explain the anisotropic vulnerability observed in Chapter 14". |
| M38 | manuscript/part_vii/ch17_feedback.md (np) | 17.6 Synthesis, l.289 to 321 | section | none | no ledger | V15 | summary of M33 to M37 | 530 | M33 to M37 | "The insights are empirical", said of five conjectural lessons. |

---

## Notes for the move

**Ch17 as a unit**

- After the move, only its intro (190 words), Prop 17.1 (UNCLEAR), Prop 17.2 (STAY) and the withdrawn paragraph (ERRATA) would be left in Volume 7.
- Prop 17.1 belongs beside Theorem 5.2 and Section 5.3. Prop 17.2 belongs beside Theorem 15.2. The four bracketed figure placeholders (17.1 to 17.4) go wherever the text goes.
- The build's `contents_note` for Chapter 17 would need rewriting.

**Duplicates to move together**

- 15.7 (M30) with Lesson 4 (M36).
- 16.9 (M31) with Lesson 3 (M35).
- Ch2 §2.7's "must have negative curvature" (a sentence, so not a row) with Lesson 2 (M34).
- 16.10's Premise 4 and the 16 opening box ("The tools had found the gauge-invariant core") restate M22 and depend on M11.

**What the author must rule on**

1. **Where Ch11 to Ch13 belong.**
   - Their subject and experiments (BIP, SQND, the Hohfeldian V4 and its gates) are those of *Geometric Ethics*: Ch8 (V4 gates; it agrees that every gate is n and that order effects come from "curvature of the continuous connection"), Ch10 (holonomy), Ch13 (quantum normative dynamics), Ch17 (BIP results).
   - I did not mark them HOME, because the volume frames them as Station 4 of its own argument, and the owner's plan folds Ethics into the series, not the reverse.
   - The numbers conflict:
     - 44.5% four-way F1 here, against Ethics' "Moral Content Transfer Fails";
     - 0.0% against 98.8% on the language probe;
     - binary 1.00 against Table 11.2's 0.61 to 0.78;
     - Dear Abby at 68,000 letters (1956 to 2020) against 20,030 (1985 to 2017);
     - N = 3,110 SQND evaluations against the source table's ~2,350.
   - A fold in either direction must settle these first.
2. **Cuneiform tables (M08, M09) and the ablation (M10):** measured or illustrative.
3. **Prop 13.3 (M14):** restate it with a continuous connection, or move the holonomy reading of the order effect to V15.
4. **Ch2's history-as-identity.** "Saussure's arbitrariness of the sign is gauge invariance", "Chomsky's deep structure is a quotient manifold", "Jakobson's distinctive features are a discrete symmetry group". I left these as STAY (related work, read in the framework's terms), as I did for the parallel case in *Cognition*. If the author treats analogy-stated-as-identity in history chapters as V15, Ch2's Summary items 1 to 4 and §2.7 join the list. That is about 1,500 words.
5. **Status words in the framework's closing passages.** 13.8 says "These are not analogies. The fiber bundle is not a metaphor for communication", and 15.7 says "The communication manifold is real". These sit against the README's "posited framework --- speculative theory awaiting instruments". Both are framework (STAY), but the wording outruns the README's own class. No V15 row unless the author rules otherwise.

**Conflicts with *Geometric Cognition***

- **Benchmark numbers.** This volume reports 8.9σ framing and a 33% recovery ceiling; *Cognition* reports 15.3σ and 38% (Still open 9). The note "(15.3σ in the later run reported in *Geometric Cognition*, Chapter 7)" is in place at 3.6.1.
- **When the framework was applied.** 14.8 says the failure modes "were predicted by the parent theory (*Geometric Reasoning*, Ch. 5--8) before the benchmarks were run". *Cognition* 17.7 says "the benchmark results are measured first, and the geometric interpretation is applied afterward". One of the two statements is wrong for the shared benchmarks.
- **The ceiling's mechanism.** 14.4.5's basin-depth reading adds a seventh explanation of the recovery ceiling to *Cognition*'s six.

**Smaller items found while reading (not rows)**

- 10.6.3 repeats the "100% ... correlative symmetry ... across languages" conflation (see Summary item 5).
- Theorem 13.3 ("Discrete Gating") carries a "Theorem" label but is supported by "*Evidence*", not a proof. The discreteness of each response is also built in, because each response is classed O or L.
- 13.7.3: the SQND data come from LLM evaluators, so the "introspective" quotations in 13.3.3, 13.4.3 and 13.5.4 are model outputs.
- The unmarked continuation of the withdrawn sentence in 12.4.4 (see M01).
