# Volume 15 inventory: *Geometric Ethics*, core (everything except Part VI)

## 1. Header

- **Volume:** *Geometric Ethics: The Mathematical Structure of Moral Reasoning* (Book 2 of the Geometric Series), web edition v1.30.
- **Repo:** `geometric-ethics`, clone at `geometric-ethics`, commit **401b9a5** ("Geometric Ethics v1.30: the cross-volume repairs that fall to this book").
- **Scope of this report:** preface, Core Objects page, the Part intro pages (I-V, VII, the Part V Prelude, and the Part VI intro page only where it summarises), Chapters 1-19, 29, 30, Appendices A-F. Chapters 20-28 (Part VI) are another agent's. Nothing in this volume is held back from publication by build.py; every file below is published.
- **Status-tag scheme.** The Preface ("Epistemic Status Tags") defines four inline tags: `[Definition / Modeling choice]`, `[Theorem (conditional)]`, `[Empirical result (preliminary / robust)]`, `[Speculation / Extension]`. It names three items as speculative: "The Orch-OR connection, the moral field equation, the conjecture that moral anomalies have a systematic source". Appendix F gives each numbered statement of Ch. 4-19 and 29 one of five statuses (Formal Definition, Modeling Axiom, Conditional Theorem, Proved, Conjecture/Proposal), plus "Withdrawn" (Axiom A3) and "Modeling choice" (Posit 12.3). Chapter 17 uses its own status column ("Observed (retrospective corpus; not preregistered)", "Observed in one language model", "Not confirmed", "Falsified", "Open"). The ledger is `ledger/claims/*.json` (PE-CLS-1.0).
- **Ledger rows in my scope:** 158 of 245. The other 87 are the 81 untagged Part VI rows and the 6 Chapter 20 predictions. By `author_status` the 158 are: Conditional Theorem 54, Modeling Axiom 38, Formal Definition 24, Proved 15, Conjecture/Proposal 14, no author_status 10, Modeling choice 1, Restated 1, "[Proved.]" 1. The 14 Conjecture/Proposal rows are Defs 13.1-13.4 and 13.7-13.9 (7), Defs 19.5-19.8 (4), and GE-PROP-20-1..3. The last three are **Propositions 29.1-29.3 of Chapter 29**, not Chapter 20, so they fall in my scope.
- **Files without the requested input:** the repo has **no `CORRECTIONS-2026-11-26.md`**. I read `CHANGES-v1.25.md` through `CHANGES-v1.30.md`, `README.md`, `DECISIONS.md` (survey-2026-11-26) and `notes/2026-11-25-hnsw-and-stratified-geometry.md` (its section 8) instead.

**Coverage.**
- **Read in full** (as text extracted from the HTML): `preface.html`; `appendix-f-...html`; `chapter-12-...html`; `chapter-13-...html`; `chapter-17-...html`; `chapter-19-...html`; `chapter-29-open-problems.html`; `chapter-30-...html`; `part-v-prelude-philosophy-engineering.html`; `core-objects-at-a-glance.html`; `appendix-c-...html`; `appendix-e-...html`; `part-vi-domain-applications.html`; part-i/ii/iii/iv/v/vii intro pages (each is a title only, about 60 words).
- **Read in part:**
  - Ch. 1 from "What Geometry Provides" to the end (not the first three sections).
  - Ch. 3: "Hohfeld" and "Moral Uncertainty" sections.
  - Ch. 5: end of §5.2 and §5.3 from "Arguments for Necessity" on.
  - Ch. 8: §8.7, §8.8, §8.10a.
  - Ch. 10: §10.5 to the end, including the Technical Appendix.
  - Ch. 11: "The Evolutionary Origin", §11.4 (start), §11.5, §11.8.
  - Ch. 14: §14.6 ("Is Responsibility Conserved?"), §14.10, §14.11.
  - Ch. 15: §15.9. Ch. 18: §18.8. Ch. 9: §9.7.
  - App. D: introduction, D.5 Step 6, D.6. App. A: "External Structures the Framework Re-Expresses".
- **Scanned only:** Ch. 2, 4, 6, 7, 9, 14, 15, 16, 18, Appendices A, B, D (remainder). Bibliography, index and table of figures were not scanned.
- **Searches run:**
  - (1) Per-section counts over every in-scope file for `conjectur|speculat|analog|\bposit|hypothes|we propose|proposal|untested|predict|future work|open problem|is curvature|is a gauge|metaphor|illustrative|fictional|simulated|hypothetical|withdrawn|refuted|falsified|retract|Orch|Penrose|D₄|SU(2)|hysteresis|conserv`.
  - (2) Every bracketed status tag.
  - (3) Paragraph-level scan of Ch. 2, 3, 4, 6, 7, 9, 14, 15, 16, 18 for `speculat|conjectur|untested|we propose|hypothes|predict|Orch|Penrose|moral analogue|not yet tested`.
  - (4) Targeted searches: "nine-dimensional" near "languages / 3,000 years"; harm-conservation phrasing; "non-abelian"; D₄, schism, contestedness, quarter-turn (each hit checked for a withdrawal mark).
  - (5) A locator for every labelled statement (Definition, Proposition, Theorem, Lemma, Corollary, Axiom, Posit, Convention, Remark) in Ch. 4-19 and 29, which gives the section each one stands in at v1.30.
  - `might`, `could be` and `suggests` were **not** scanned.

## 2. Summary

**60 candidates:**

| disposition | rows | approx. words |
|---|---|---|
| V15 | 25 | about 11,100, of which Chapter 13 is about 5,800 and §19.13 about 3,400 |
| ERRATA | 11 | about 1,450 (9 already marked in the text; 3 not marked; one partly marked) |
| SIMULATED | 2 | about 700 |
| UNCLEAR | 22 | about 8,700; plus about 18,300 if Ch. 18 and Ch. 19 (U22) move whole |
| HOME | 0 decided | Ch. 18/19 as possible HOME:geometric-ai is listed under UNCLEAR |

**What matters most:**

1. **Chapter 13 (Quantum Normative Dynamics) is the largest V15 block.**
   - The Preface tags it "[Speculation / Extension.]". Seven ledger rows (Defs 13.1-13.4, 13.7-13.9) are Conjecture/Proposal, so ledger and disposition agree.
   - The chapter cannot move whole. Def 13.5 (Modeling Axiom) and Def 13.6 (Formal Definition) stay. So do two measured passages: the order-effect paragraph in §13.5 and the CHSH update in §13.9.
   - Theorem 13.1 and Propositions 13.1-13.4 are Conditional Theorems whose conditions are the conjectural definitions, so they are UNCLEAR.
   - Material elsewhere depends on it: Ch. 1 (two Orch-OR paragraphs), Ch. 3, §17.5, §19.10 L1, App. C Study 2, App. D.2 Step 2, App. E E.3(iv).
2. **§19.13 (four "Proposal" canonicalization tensors, Defs 19.5-19.8) is V15.** Its rows are Conjecture/Proposal. The text says "All four are proposed upgrades; none is yet implemented in DEME V3." Proposition 19.5 rests on Def 19.5, so it is UNCLEAR.
3. **Harm conservation (GE-HARM-CONSERVATION, withdrawn) is UNCLEAR, and it is the largest ruling the author has to make.**
   - The ledger says the withdrawn claim is absent from the text and only representation-invariance remains. The v1.30 text still says:
     - "The conservation law states: dℋₐ/dt = 0 for each a, along any extremal path" (§12.6);
     - "Consequence 4: Moral Debt Persists … It does not 'heal with time'" (§12.7);
     - "Harm is conserved across translations" (§12.6);
     - "Harm conservation across re-description is supported" (§17.13);
     - "This is a fact about moral geometry" (§18.8);
     - "a conserved Noether charge" (Preface, Core Objects).
   - The text does not decide whether these restate the withdrawn law (ERRATA) or the retained invariance (STAY).
4. **The ledger and Appendix F disagree with the text in several places, and this affects the conjecture test:**
   - Props 29.1-29.3 are Conjecture/Proposal in the ledger and Appendix F, but the text proves them (UNCLEAR).
   - Appendix F's **Dependencies column still uses pre-renumbering references**, for example Prop 14.2 depends on "Defs 13.1-13.2", Prop 13.1 on "Defs 12.1-12.2", and Lemma 9.1 still lists the withdrawn Axiom A3.
   - Ledger row GE-AXIOM-A3 is still "classified / Modeling Axiom" although the text withdraws the axiom.
   - **58 of the 158 ledger rows cite a v1.24 section that is wrong for v1.30.** None vanished (section 5).
5. **Several passages present evidence that has no run record, or comes from simulation:**
   - §17.14 presents code size and "millions of simulated advice-column dilemmas" as "definitive empirical validation" (SIMULATED, not marked).
   - The Dear Ethicist "players" findings in §17.4 conflict with the book's statement that no human test has been run (UNCLEAR).
   - §17.5 Prediction 1 cites "preliminary evidence", where CHANGES-v1.25 says no test has been run (UNCLEAR).
   - §17.6 rests on euphemism and temporal-persistence analyses with no source (UNCLEAR).

## 3. Candidate table

`volume` is *Geometric Ethics* for every row.

**File key:**

| key | file |
|---|---|
| pref | `preface.html` |
| core | `core-objects-at-a-glance.html` |
| prel | `part-v-prelude-philosophy-engineering.html` |
| ch1 | `chapter-1-introduction-why-geometry.html` |
| ch3 | `chapter-3-historical-precursors-geometry-before-geometry.html` |
| ch5 | `chapter-5-the-moral-manifold.html` |
| ch8 | `chapter-8-stratification-boundaries-thresholds-and-phase-tra.html` |
| ch10 | `chapter-10-moral-dynamics-parallel-transport-holonomy-and-th.html` |
| ch11 | `chapter-11-moral-reasoning-as-optimal-search.html` |
| ch12 | `chapter-12-noether-s-theorem-for-ethics-symmetry-invariance-.html` |
| ch13 | `chapter-13-quantum-normative-dynamics-superposition-measurem.html` |
| ch14 | `chapter-14-collective-moral-agency-aggregation-emergence-and.html` |
| ch17 | `chapter-17-empirical-evidence-for-geometric-ethics.html` |
| ch18 | `chapter-18-geometric-ethics-for-artificial-agents.html` |
| ch19 | `chapter-19-the-deme-architecture-and-erisml.html` |
| ch29 | `chapter-29-open-problems.html` |
| ch30 | `chapter-30-conclusion-the-geometry-of-maybe.html` |
| appC | `appendix-c-human-subjects-research-roadmap.html` |
| appD | `appendix-d-end-to-end-case-studies.html` |
| appE | `appendix-e-skeptic-s-appendix-objections-alternatives-and-fa.html` |
| appF | `appendix-f-mathematical-ledger-status-of-formal-claims.html` |

**Abbreviations used in the table:**
- V15 conditions: (1) claims about the domain, (2) no derivation or measurement, (3) not withdrawn or refuted.
- C/P = Conjecture/Proposal (Appendix F / ledger author_status).
- MA = Modeling Axiom; FD = Formal Definition.
- "rows marked … / not marked" refers to the text.

### 3a. V15

| # | file | where | unit | label (exact) | ledger | disp. | clause | words | depends | note |
|---|---|---|---|---|---|---|---|---|---|---|
| V1 | ch1 | "What This Book Is Not", the bracketed paragraph on Penrose and Hameroff | statement | "[Speculation/Extension.]" ("a tantalizing — and entirely speculative — possibility") | no ledger | V15 | volume labels it speculative; (1)-(3) hold | 100 | none; Ch. 13 cites it ("the Penrose-Hameroff speculation noted in Chapter 1") | The next paragraph (Penrose's Gödel argument, "involves non-computable elements", about 95 words) is untagged and of the same kind. Below unit size, so not listed; the author may want it to travel with V1. |
| V2 | ch1 | "The Suspicious Coincidence", Orch-OR paragraph | statement | "[Speculation/Extension.]" | no ledger | V15 | labelled speculation; also an untested prediction ("moral decisions with greater 'gravitational weight' … resolve faster") | 175 | Ch. 13 | It says "The speculative Orch-OR connection is developed formally in Chapter 13". Chapter 13 does not develop it; it only mentions it in §13.1. |
| V3 | ch3 | "Moral Uncertainty: Superposition and Structured Credence" › "Geometric Reading" | section (h3) | none ("The analogy with quantum superposition is structural, not merely metaphorical") | no ledger | V15 | analogy stated as identity; preview of Ch. 13 | 230 | Ch. 13 | The rest of Ch. 3 is history (STAY). Ch. 13 §13.1 cites this as "Chapter 3 (§3.7)", but Ch. 3 has no numbered sections. |
| V4 | ch8 | §8.7 › "Critical Phenomena" | section (h3) | none ("These phenomena are empirically observable and provide indirect evidence…") | no ledger | V15 | untested predictions, no registration; analogy (critical slowing down) | 150 | Def 8.10 (stays) | No measurement is cited for "enhanced moral anxiety", "amplified disagreement" or "slow moral deliberation". |
| V5 | ch8 | §8.7, block titled "Phase Transitions as Symmetry Restoration" | statement (titled block) | none ("The stratified structure predicts that this dissolution propagates from decision points outward") | no ledger | V15 | untested prediction; analogy stated as identity ("high moral temperature") | 155 | V₄ (§8.4) | none |
| V6 | ch10 | §10.6 › "Sources of Moral Curvature" | section (h3) | none | no ledger | V15 | domain claims about causes of curvature, no measurement (§29.2: "curvature has not been directly measured") | 310 | Defs 4.5, 10.1 | Source 1 contains a generic derivation ("varying metric ⇒ generically nonzero curvature"); Sources 2-4 are physics analogies (mass curves spacetime, black-hole tidal forces, three-body problem). Source 1 alone might STAY. |
| V7 | ch10 | §10.6 › "Curvature and the Moral Metric: An Equation?" | section (h3) | "[Speculation/Extension.]" | no ledger | V15 | labelled speculation; the Preface names "the moral field equation" as speculative | 225 | none | It duplicates §29.4, which STAYs as an open problem. The author may prefer one pointer. |
| V8 | ch11 | §11.3 › "The Evolutionary Origin" | section (h3) | none ("Biological evolution and cultural evolution have provided these approximations") | no ledger (Cor 11.1 itself is GE-COR-11-1, Conditional Theorem, STAY) | V15 | extrapolates a complexity result to evolutionary history and to phenomenology ("The phenomenology is the interface") | 225 | Thm 11.2, Cor 11.1 | Cor 11.1 as stated ("any resource-bounded agent … requires pre-compiled heuristic functions") stays. The Preface repeats the claim ("which is why evolution pre-compiled these heuristics"). |
| V9 | ch12 | §12.8 › "The Correlative Symmetry as a Conservation Law" | section (h3) | none | no ledger | V15 | analogy stated as identity ("can be understood as a discrete conservation law"; "analogous to quantum anomalies"); this is the Preface's "moral anomalies" speculation | 140 | the 87% / 82% rates (stay in Ch. 17) | Same reading appears in Ch. 1 ("precision measurements … analogous to anomaly measurements"), §17.3 "The Anomaly" (measurement plus open question, STAY) and §29.5 (open problem, STAY). |
| V10 | ch13 | running-example box (Priya) | section | "RUNNING EXAMPLE — Priya's Model" | no ledger | V15 | travels with Ch. 13; states superposition as fact ("This is not indecision—it is the quantum moral state") | 110 | Ch. 13 | A fictional illustration, not evidence. |
| V11 | ch13 | §13.1 Why Quantum? | section | "[Modeling choice.]" on the "mathematical, not metaphysical" sentence | no ledger | V15 | Preface tags Ch. 13 "[Speculation / Extension.]"; asserts "genuine superposition" | 425 | Ch. 3, 7, 12 | Refers to "Chapter 7 (§7.6)", but Ch. 7 has no numbered sections. |
| V12 | ch13 | §13.2 The Moral Hilbert Space | section | "Definition 13.1 (Moral Hilbert Space)." | GE-DEF-13-1, exploratory, C/P | V15 | C/P row; agrees with ledger | 460 | Def 5.1, metric g | none |
| V13 | ch13 | §13.3 Superposition: Deliberation as Quantum State | section | none | no ledger | V15 | identity claim ("Before a decision is made, the agent's moral state is a superposition") | 495 | Def 13.1 | none |
| V14 | ch13 | §13.4, without Prop 13.1 | section | "Definition 13.2 (Moral Observable)." | GE-DEF-13-2, exploratory, C/P | V15 | C/P row | 525 | Def 13.1 | Prop 13.1 is listed at U6. |
| V15 | ch13 | §13.5 Interference, without the "Empirical observation (February 2026)" paragraph | section | none | no ledger | V15 | untested predictions ("Violation of the law of total probability", "Conjunction/disjunction errors"), no registration | 710 | Defs 13.1-13.2 | The order-effect paragraph (about 95 words, one LLM) is a measurement: STAY in Ch. 17. It ends with the stray fragment at E11. It says the empirical programme is "outlined in Chapter 16"; it is in Chapter 17. |
| V16 | ch13 | §13.6 The Density Matrix | section | "Definition 13.3 (Density Matrix)."; "Definition 13.4 (Moral Decoherence)." | GE-DEF-13-3, GE-DEF-13-4, exploratory, C/P | V15 | C/P rows | 435 | Def 13.1 | none |
| V17 | ch13 | §13.7 › "The Quantum Stratified Lagrangian", "The Moral Schrödinger Equation", "Tunneling Across Moral Barriers" | sections (h3) | "Definition 13.7 (Moral Hamiltonian)."; "Definition 13.8 (Moral Tunneling)." | GE-DEF-13-7, GE-DEF-13-8, exploratory, C/P | V15 | C/P rows; "This is the geometric content of moral conversion" (identity claim) | 600 | Def 13.5 (stays), Defs 8.3/8.7 | The first three h3s of §13.7, with Def 13.5 (MA) and Def 13.6 (FD), STAY (section 4). Def 13.7's convention cites "Theorem 13.5", which does not exist (Prop 13.1 is meant). |
| V18 | ch13 | §13.8 Entanglement | section | "Definition 13.9 (Moral Entanglement)." | GE-DEF-13-9, exploratory, C/P | V15 | C/P row; maps the measured 87% onto ρ = 0.87·Ψ⁺ + 0.13·noise (an analogy, not a measurement) | 460 | Def 13.3; Ch. 14 | §17.8 lists "Entanglement (collective) … Not yet tested". |
| V19 | ch13 | §13.9, without "Empirical Update: CHSH Tests …" | section | none ("The quantum extension is the component of this framework most likely to be revised or abandoned") | no ledger | V15 | domain claims ("The quantum extension is needed for: … Moral conversion … Collective obligations") | 430 | Ch. 13 | The CHSH block (about 250 words) is a measurement (STAY) and holds the SU(2) refutation (E5). |
| V20 | ch13 | §13.10 Worked Example: The Whistleblower's Dilemma | section | none | no ledger | V15 | worked example of C/P definitions; it moves with them | 625 | Defs 13.1-13.9 | Fictional (Emma). App. D.2 has a "Quantum Aspect" step that depends on it. |
| V21 | ch13 | §13.11 Summary | section | none | no ledger | V15 | summary of V12-V20 | 305 | none | none |
| V22 | ch13 | closing coda ("The moral world admits superposition. … This is not a metaphor.") | section | none | no ledger | V15 | identity claim | 200 | none | none |
| V23 | ch17 | §17.15 › "Lossless compression comes from symmetry, not from rank" | section (h3) | section status: "Conjectural for the bridge to symmetry-based lossless compression" | no ledger | V15 | volume labels it conjectural; the text says "not a measured compression ratio on real data" | 225 | V₄ (§12.3), BIP | The measured parts of §17.15 STAY. §12.3's last paragraph states the bridge as fact ("it is this exact symmetry - not the spectrum - that governs…"). It says "Chapter 3 established that the Hohfeldian modalities close under a discrete symmetry group"; V₄ is established in §8.4 / §12.3. |
| V24 | ch19 | §19.13 Tensor-Structured Canonicalization, without Prop 19.5 | section | "Proposal 1: Rank-2 Internal Representation Tensor" … "Proposal 4: Rank-4 Temporal Tracking and Moral Holonomy"; "All four are proposed upgrades; none is yet implemented in DEME V3." | GE-DEF-19-5..19-8, exploratory, C/P | V15 | C/P rows; agrees with ledger | 3,370 | Thm 18.1, Defs 4.6, 6.4, 10.3, 14.3; §17.10 numbers | §29.8 points here ("See also Section 19.13"). Its "Empirical support" paragraph cites Thiele (unpublished) LaBSE probe F1 as "confirm[ing] that the tensor's action generalises", but the tensor is not built. Stale references inside: "Chapter 14" for contraction loss, "Chapter 13" for collective agency, "Chapter 14 (Sections 13.3–13.4)". |
| V25 | core | "Claims Ladder", row "Human moral cognition obeys BIP" | statement (table row) | "Hypothesis" / "Not yet directly tested" / "Future work" | no ledger | V15 | labelled hypothesis, untested, no registration | 12 | Axiom 5.1 (stays) | Axiom 5.1 (MA) is a requirement on evaluations. This row is the empirical hypothesis about people. |

### 3b. ERRATA

| # | file | where | unit | label | ledger | disp. | clause | words | depends | note |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | ch12, ch8, ch9, prel | §12.3: Axiom A3, the "Withdrawn." block (Theorem 12.3), "Why the uniqueness argument fails"; §8.4 paragraph retiring D₄; Ch. 9 TA Lemma 9.1 "restated for V₄"; Ch. 12 TA Prop A.2 "Restated for V₄"; §17.0.2 "(… the D₄ once claimed was not found)" | statements | "[Withdrawn in v1.25.]"; "Withdrawn." | GE-D4-MEASURED, GE-PROP-8-3, GE-THM-12-2, GE-THM-12-3, GE-LEMMA-9-1, GE-PROP-A-2: all status `withdrawn` | ERRATA | withdrawn statements still in text | about 370 | V₄ replacements: GE-PROP-8-3-V4, GE-THM-12-2-V4, GE-LEMMA-9-1-V4, GE-PROP-A-2-V4 (proved), GE-POSIT-12-3 | **Marked** everywhere. A search of all D₄ mentions in scope found none unmarked except E4. Lemma A.2 (Aut(C₄) ≅ D₄, "true; no longer used") is true mathematics: STAY. |
| E2 | ledger vs ch12 / appF | Axiom A3 "Cyclic ordering from normative logic" | statement | text: "[Withdrawn in v1.25.]"; Appendix F: "Withdrawn" | GE-AXIOM-A3: class exploratory, status `classified`, author_status "Modeling Axiom" | ERRATA | withdrawn statement; the ledger row disagrees with the text | 100 | Lemma 9.1, A5 | Text **marked**; ledger **not updated**. |
| E3 | appF | row "Lemma 9.1 … V₄ Constraint on Metric Components (restated for V₄)", Dependencies column | statement (table cell) | "Def A.1, Axiom A1–A3" | GE-LEMMA-9-1-V4 (proved; "conditional on Def. A.1 condition 5") | ERRATA | lists a withdrawn axiom as a premise | 10 | none | **Not marked.** v1.29 fixed the same defect for Thm 12.2, Posit 12.3 and A5 but not for this row. |
| E4 | ch17 | §17.11 › Discoveries › "Discovery 1: Non-commutativity of moral evaluation." | statement | "Discovery 1" | no ledger | ERRATA | residue of the withdrawn non-abelian D₄: "This discovery was the empirical origin of the non-commutative framework in Chapter 12" (Ch. 12 is now abelian V₄) | 140 | none | **Not marked** in this paragraph. "From Discovery to Formalization" a few paragraphs later is marked ("v1.24 encoded it as the non-abelian D₄, now withdrawn"). |
| E5 | ch13, ch17, ch12 | §13.9 "Empirical Update: CHSH …" › Interpretation; §17.10 "Theory revision" paragraph; Cor 12.1 | statements | "[Empirical result.]"; "Corollary 12.1 … [Theorem (conditional) / Empirical result]" | GE-SU2-GAUGE, `refuted` | ERRATA | refuted statement (SU(2)ᵢ × U(1)ᴴ) still described | about 350 | none | **Marked.** The CHSH measurement itself STAYs. Cor 12.1 has no Appendix F row and no ledger row. |
| E6 | ch17 | §17.10 › "Double-Blind Context Experiment (N = 630)" | statement | "[Empirical result (preliminary).]"; "Hysteresis is accordingly removed from the confirmed predictions." | GE-HYSTERESIS, `refuted` | ERRATA | refuted prediction recorded | 280 | none | **Marked.** Ledger scope "Book §16.10/§17.10" is stale: §16.10 is now "The Modesty of the Framework". |
| E7 | ch17 | §17.7b, "Falsified: the schism conjecture." | statement | as quoted | GE-ERT-SCHISM, `refuted` | ERRATA | refuted conjecture | 55 | none | **Marked.** Also listed in §30.4. |
| E8 | ch17 | §17.7b, "Falsified: angular contestedness." | statement | as quoted | **no ledger row** | ERRATA | refuted claim | 55 | none | **Marked.** The ledger needs a row. |
| E9 | ch5 | §5.3 › "Arguments for Necessity and Sufficiency", the "Sufficiency." paragraph | statement (run-in label) | "Sufficiency." | GE-PURITY-COMPLETENESS, `refuted` | ERRATA | refuted completeness claim still argued ("strong evidence that the nine dimensions capture the space") | 80 | Def 5.2 | **Partly marked**: the next paragraph ("Since v1.24 that condition has been met") and "What the measurements say (v1.25)" record the falsification, but the Sufficiency paragraph is unchanged. "Formal Statement" still explains "We say 'at least'", though Def 5.2 no longer says "at least". |
| E10 | appE | E.1 › "Objection 3: Overfitting to philosophical taxonomy." (Response) | statement | "Objection 3" | no ledger (related: GE-PURITY-COMPLETENESS) | ERRATA | states what §5.3 (v1.25) withdrew: "the nine dimensions are not chosen but derived" (§5.3: "the specific count of nine is a design choice"; "not a discovered empirical dimensionality") | 90 | App. C Study 4 | **Not marked.** E.3 (iii)'s falsifier ("fewer than 6 independent factors") is also not reconciled with §5.3's effective rank 5.19 ("read literally that test has failed", on learned text representations). |
| E11 | ch13 | §13.5 › "Empirical Signatures of Moral Interference", end of the "Empirical observation (February 2026)" paragraph | build residue inside a section | none: a stray inline math span "6.3\sigma p < 10^{-21} {\widehat\Pi}_a{\widehat\Pi}_b \neq …" | no ledger | ERRATA | v1.25 says the "p < 10⁻²¹ … two-sided z-test was wrong" for the 10% noise rate; the fragment still shows it, unqualified | about 15 | none | **Not marked.** It comes from the docx→HTML conversion. Similar fragments in §17.13 ("6.3\sigma") and §30.5 ("\times 6.3\sigma") repeat a number that is qualified, not withdrawn (see section 5). It is listed here for completeness, though it is below unit size. |

### 3c. SIMULATED

| # | file | where | unit | label | ledger | disp. | clause | words | depends | note |
|---|---|---|---|---|---|---|---|---|---|---|
| S1 | ch17 | §17.14 Coda: The Philosophy Engineering Code Corpus (all three h3s) | section | none | no ledger | SIMULATED | simulated runs and code size presented as evidence: "To provide this definitive empirical validation …"; "By running millions of simulated advice-column dilemmas, this engine actively measures the gauge structure"; "The computational corpus definitively falsifies this critique" | 460 | Ch. 19 | **Not marked** as simulated evidence; no numbers or run records are given. It also claims agi-hpc answers "compositional containment at scale", while §29.8 says "the formal composition guarantees for multi-system containment remain open" (a conflict). Line counts disagree within the section ("1.26M" and "1.2-million-line"). |
| S2 | appD | D.5 › "Step 6: Contraction Loss and the Paris Agreement", and the D.6 sentence "contraction loss has measurable physical consequences (0.3°C additional warming)" | section (h3) plus one summary sentence | "Hypothetical NDC commitments (reflecting political feasibility)" | no ledger | SIMULATED | illustrative case presented as evidence about the real NDC framework: "it translates to approximately 0.3°C of additional warming"; "The contraction loss of the NDC framework is systematically biased toward powerful nations" | 220 | D.5 Steps 1-5 | **Partly marked**: the inputs are labelled hypothetical, the conclusion is not. The rest of App. D is worked examples (STAY). |

### 3d. UNCLEAR

| # | file | where | unit | label | ledger | disp. | clause | words | depends | what would decide it |
|---|---|---|---|---|---|---|---|---|---|---|
| U1 | ch5 | §5.2 › "Our Choice: Structured Situations", bracketed paragraph | statement | "[Modeling choice.]" | GE-CROSSLINGUAL (exploratory: "The nine-dimensional moral structure is stable across 109,294 passages, 11 languages and 3,000 years") | UNCLEAR | justifies the model by evidence the book does not report: "the cross-lingual evidence of §17.7 shows stable dimensional weights in 11 languages spanning 3,000 years"; "any framework satisfying the three axioms of Chapter 9 produces an equivalent space" | 155 | §17.3 (only the O/P axis transfers; "Moral Content Transfer Fails"), §5.3 | An author ruling, either a correction as v1.29 made for Ch. 24/26, or V15 as an unmeasured domain claim. The modeling-choice label itself STAYs. |
| U2 | ch10 | §10.5 › "The Holonomy Group", "Selective path dependence." | statement | "[Empirical result (preliminary).]" | no ledger | UNCLEAR | measured result, but the text does not say who or what made the N = 640 evaluations (CHANGES-v1.29 open item 4); it generalises to "a precise structural prediction: within-type moral operations commute; cross-type operations do not" | 195 | V₄ (§8.4); App. C Study 2 | A source record. If an LLM made the evaluations, it is STAY labelled model-mediated; the generalisation is an unregistered prediction (V15). |
| U3 | ch10 | §10.11 Curvature and Moral Disagreement | section | none | no ledger | UNCLEAR | claims conditional on nonzero moral curvature ("If the curvature is nonzero …"), which §29.2 and §17.7 say is unmeasured; the analogue of a conditional theorem on a conjecture | 295 | §10.6 | An author ruling (V15 under the conjecture-condition reading). §10.12 restates it unconditionally: "The moral manifold is not flat. It is curved by the inhomogeneous distribution of commitments…". |
| U4 | ch12 (main); also pref, core, ch1, ch3, ch10, ch17, ch18, ch30 | §12.6 The Invariance of Harm Accounting (incl. Def 12.2 "Harm is the Noether charge…", "The conservation law states: dℋₐ/dt = 0 …", "Harm is conserved across translations"); §12.7 (esp. "Consequence 4: Moral Debt Persists"); §12.10-12.11 and coda ("as automatically as the geometry of spacetime generates the conservation of energy"); §18.8 ("This is a fact about moral geometry"); §30.2 "The Conservation Law"; §17.13 bullet "Harm conservation across re-description is supported"; Preface "a conserved Noether charge [Theorem (conditional on BIP)]"; Core Objects (Thm 12.1 row); Ch. 1 "What Geometry Provides" ("implies a conservation law for harm"); Ch. 3, §10.12 | sections plus labelled statements | "Definition 12.2 (Harm)"; "Theorem 12.1 (Moral Noether's Theorem). [Theorem (conditional on BIP).]" | GE-HARM-CONSERVATION (`withdrawn`); GE-THM-12-1 (Conditional Theorem); GE-DEF-12-2 (MA); GE-AXIOM-A4 (MA) | UNCLEAR | the ledger says the withdrawn thesis "is absent from the published text" and only representation-invariance remains. The text still asserts conservation along trajectories (dℋ/dt = 0; moral debt "does not 'heal with time'"). §12.1 and App. E E.6 give the weaker instrumental reading. The text does not decide which reading governs | about 2,350 (§12.6 1,010; §12.7 660; §18.8 380; §30.2 140; scattered sentences about 150) | Prop 15.2 and §15.10; §17.6 (U13); No Escape connection (§12.9) | An author ruling: which sentences state the withdrawn law (ERRATA) and which state the retained invariance (STAY). §12.7 Consequence 4 and §17.6 "Temporal persistence" are the clearest cases of conservation over time. |
| U5 | ch12 | §12.10 › "What the Conservation Law Does Not Say", item "4. That re-description invariance is the only moral symmetry." | statement | "[Speculation/Extension.]" | no ledger | UNCLEAR | author-tagged speculation, but phrased as an open question; open-problem lists STAY | 70 | §29.5 "Beyond the BIP" (STAY) | An author ruling. Suggested: STAY with §29.5. |
| U6 | ch13 | §13.4 › "The Uncertainty Principle for Moral Observables" | statement | "Proposition 13.1 (Moral Uncertainty Principle)" (no inline tag) | GE-PROP-13-1, Conditional Theorem | UNCLEAR | Conditional Theorem whose condition (Hilbert-space observables, Defs 13.1-13.2) is C/P. Appendix F lists deps as "Defs 12.1–12.2", apparently the pre-renumbering name of Defs 13.1-13.2 | 255 | Defs 13.1-13.2 | An author ruling. The mathematics is Robertson's inequality; the "moral interpretation" is the V15 part. |
| U7 | ch13 | Technical Appendix | statement | "Theorem 13.1 (Decomposition of ℋ by Strata). [Theorem (conditional).]" | GE-THM-13-1, Conditional Theorem | UNCLEAR | condition Def 13.1 is C/P | 335 | Def 13.1; Prop 8.1 (whose proof step is an open finding) | An author ruling. |
| U8 | ch13 | Technical Appendix | statements | "Proposition 13.2 (Conservation of Probability Under Moral Evolution)"; "Proposition 13.3 (Tunneling Rate Through a Moral Barrier)"; "Proposition 13.4 (Entanglement Entropy of Correlative States)" | GE-PROP-13-2, -13-3, -13-4, Conditional Theorem | UNCLEAR | conditions Defs 13.7, 13.8, 13.9 are C/P | 485 | Defs 13.7-13.9 | An author ruling. Prop 13.4 carries "(Corrected in v1.25.)". |
| U9 | ch14 | §14.10 › "The Emergent Properties Criterion" | statement | "Proposition 14.2 (Criterion for Emergent Moral Property)" | GE-PROP-14-2, Conditional Theorem, `uses: []` | UNCLEAR | Appendix F lists "Defs 13.1–13.2" (C/P) as its dependencies. The statement uses the institutional manifold and the structure tensor (Defs 14.3, 14.5), so the entry looks like a stale v1.24 reference | 225 | Def 14.3, Def 14.5 (untagged, no row) | Correct the Appendix F dependency; then STAY. |
| U10 | ch17 | §17.4 › "Preliminary Findings" | section (h3) | "Gate discreteness confirmed."; "Correlative symmetry is imperfect but systematic."; "Path-dependence is detectable."; "Context salience shifts dimension weights." | no ledger | UNCLEAR | reports results from "players" (mean Bond Index ≈ 0.13; path dependence "small but significant"). §17.7b says the human study "has been proposed … it has not been run"; §17.7 says the probes were "tested with limited populations". Who the players were is not stated | 240 | §17.8 table rows "Supported (small effect)"; §17.7a "Order effects … Dear Ethicist (93) … Preliminary" | A run record. If no record exists, mark the findings SIMULATED or remove them, as v1.25 did for the fuzz study. It also attributes 87% / 82% to "the Dear Abby corpus"; §17.3 gives them as BIP-experiment rates. |
| U11 | ch17 | §17.5 › "Prediction 1: Violation of the Law of Total Probability" | statement | "Status. … Preliminary evidence from the Dear Ethicist probes suggests similar violations in moral contexts" | no ledger | UNCLEAR | it is V15 if untested and unregistered; but the text claims preliminary evidence, and CHANGES-v1.25 says "Total probability: the book did not claim it … No test has been run" | 115 | Ch. 13 §13.5 (V15) | A run record or a correction; without one it is V15. |
| U12 | ch17 | §17.5 › "Prediction 3: Interference in Deliberation"; §17.11 "Discovery 3: Timing interference." | statements | "Status: Not confirmed." | no ledger | UNCLEAR | tested (N = 12,000) and null. Not V15 (a measurement exists) and not marked refuted. "Not confirmed" vs refuted decides whether Ch. 13's interference material is ERRATA | 230 | Ch. 13 §13.5, §13.10 | An author ruling: refuted (ERRATA, add a ledger row) or inconclusive (STAY as a measurement). |
| U13 | ch17 | §17.6 Evidence for the Invariance of Harm Accounting | section | §17.8 status "Supported (indirect)"; §17.7a "Harm invariance … [to add] … supported" | no ledger (GE-HARM-CONSERVATION related) | UNCLEAR | "Euphemism detection. Preliminary analysis of the Dear Abby corpus suggests …" and "Temporal persistence …" have no source or numbers; "The perfect transfer indicates that the harm charge is conserved" infers harm from deontic transfer | 265 | U4 | Source records for the two analyses, and the U4 ruling. |
| U14 | ch17 | "Moral Axis Variation Structure" (unnumbered h2) and §17.11 "Discovery 2: Three-regime variation structure." | sections / statements | "[Empirical result.]" | no ledger | UNCLEAR | measured on an LLM judge, but "its data are not in the released repositories" and "the two reports of this study disagree" (text marks both). The eigenvalue / "stiff directions … curvature is locally flat" reading has no derivation | 240 | §17.11 | Release of the fuzz-study data (then STAY). The interpretive sentences are V15 in any case. |
| U15 | ch19 | §19.10 The Grand Unified AI Safety Stack (both h3s) | section | "[Conceptual.] The seven-layer stack below is a map of the research programme, not of the released software" | no ledger | UNCLEAR | a conceptual architecture with no build; "The Safety Stack as a Fiber Bundle" (110 words) is an analogy stated as identity ("Each layer is a fiber over the moral manifold"). L1 calls QND (Ch. 13) "the foundational mathematical layer" | 500 | Ch. 13, 12, 17, 19 | An author ruling: is "[Conceptual.]" a proposal (V15, like §19.13) or a description of the programme (STAY)? |
| U16 | ch19 | §19.13 › Proposal 1 | statement | "Proposition 19.5 (Gauge-Fiber Severance)" … "(Corrected in v1.25.)" | GE-PROP-19-5, Conditional Theorem, uses GE-DEF-19-5 (C/P) | UNCLEAR | Conditional Theorem whose condition is a C/P definition | 210 | Def 19.5 | An author ruling. Its withdrawn v1.24 clause ("drops to chance by structural impossibility") is corrected in place (marked). |
| U17 | ch29 | Technical Appendix | statements | "Proposition 29.1 (Curvature Detection Criterion)", "Proposition 29.2 (Torsion Detection Criterion)", "Proposition 29.3 (Meta-Metric Existence)" | GE-PROP-20-1, -20-2, -20-3: exploratory, **C/P**; Appendix F also "Conjecture/Proposal" | UNCLEAR | **ledger vs text disagreement**: each proposition carries a proof (standard differential geometry; the DeWitt supermetric), so by the text it would STAY. The ledger and Appendix F class it as a V15 candidate | 600 | Props 10.2, 10.3; Thm 9.1 | An author ruling on the Appendix F status. Suggested: Proved or Conditional Theorem. Ledger IDs still say 20.x. Prop 29.3 carries "(Corrected in v1.25.)". |
| U18 | ch1, ch30, pref, ch8 | Ch. 1 "The Arc of the Book", Part VI paragraph; §30.3 item "8. The framework applies across domains"; Preface "Domain specialists …" paragraph; §8.10a "Remark (Domain Instantiations)" | statements / paragraphs | none ("Risk is manifold curvature. The moral manifold is cross-religiously invariant. … The alignment problem is scalar irrecoverability applied to reward functions"; "the Genesis Fall is an epistemic impossibility theorem") | Part VI rows are untagged | UNCLEAR | these restate Part VI claims as identities. Their status follows the Part VI inventory. "Cross-religiously invariant" rests on Ch. 24 results that v1.29 says have no source | about 645 | Ch. 20-28 | The Part VI dispositions. These summaries must be rewritten on any split anyway. |
| U19 | prel | §17.0.3 › "What is objective vs. what is governed?" | statement (run-in label) | as quoted | GE-POSIT-12-3 (Modeling choice); GE-THM-12-1 (Conditional Theorem) | UNCLEAR | calls "V₄ symmetry, harm-accounting invariance, stratification, correlative lock" "empirical findings … discovered, not chosen". The book classes these as proved-from-axioms, a posit, a conditional theorem and model-mediated observations | 95 | Ch. 8, 12, 17 | An author ruling (a correction, or V15 as a domain claim beyond the evidence). |
| U20 | appC | Appendix C, whole (C.1-C.6) | chapter (appendix) | "These protocols are offered as a research program, not as completed studies." | no ledger | UNCLEAR | untested predictions about people with confirmation and falsification thresholds, but **no registration** (C.6: "All studies should be preregistered"). STAY needs a sealed registration; V15 covers unregistered untested predictions. C.4's premise ("Chapter 9 predicts … (at least) nine independent dimensions … ≥ 8 independent factors") is out of date against §5.3 | 1,210 | BIP, Ch. 8, 10, 13 (C.2 "QND model"), §5.3 | Registration (STAY) or an author ruling. If it stays, C.4 needs restating for the v1.25 chart. |
| U21 | core | "Claims Ladder", row "AI safety reduces to structural containment" | statement (table row) | "Programmatic claim" / "Not yet established" | no ledger (GE-NOESCAPE is the conditional theorem) | UNCLEAR | a claim about the world beyond the conditional Theorem 18.1, with no derivation; but it is the book's programme, repeated in §30.4 ("The theorem reduces AI safety …") and §30.6 | 13 | Thm 18.1 | An author ruling. |
| U22 | ch18, ch19 | Ch. 18 whole; Ch. 19 without §19.13 | chapters | none | GE-THM-18-1, GE-DEF-18-1, GE-PROP-18-x, GE-DEF-19-1, GE-PROP-19-1..4 (all STAY-class) | UNCLEAR (HOME:geometric-ai?) | the subject (AI alignment, structural containment, DEME) is *Geometric AI*'s domain. But these are Part V of Ethics, not the Part VI domain chapters the owner named | about 18,300 | the whole core; §29.7-29.8 | An author ruling. Overlaps found: AI `part_ii/ch08_no_escape.md` restates Thm 18.1 as its Theorem 8.1 and says "the volume gives no proof" (Ethics §18.6 has the proof); AI `appendices/appendix_b_deme_code.md` overlaps Ch. 19 and App. B. Not checked claim by claim. |

## 4. Kept (STAY) inside candidate chapters, for the move

These are not candidates. They are listed because they sit inside chapters that move or split:

- **Ch. 13:**
  - Def 13.5 (Stratified Lagrangian, GE-DEF-13-5, MA) and Def 13.6 (Junction Conditions, GE-DEF-13-6, FD), in the first three h3s of §13.7 (about 370 words).
  - The order-effect paragraph of §13.5 (one LLM; duplicates §17.5 / §17.10).
  - The CHSH update of §13.9 (measured null).
- **Ch. 29:** every open-problem section stays, including the "[Speculation/Extension.]"-tagged signature question (§29.3) and the moral field equation (§29.4). §29.14 calls the latter "a conjecture", but §29.4 says "No moral field equation has been derived or proposed." The anomaly hypotheses (§29.5) and "Discrete symmetry beyond V₄" (§29.13a, citing Conjecture 22.1 of Part VI) also stay.
- **Ch. 30:** the record of losses in §30.4 ("Crucially, two predictions have already been falsified … Since v1.24 four more have fallen") stays as the ERRATA record.

## 5. Ledger section check (v1.24 scope vs v1.30 HTML)

- **Method.** For every in-scope row I read the section in the row's `scope`. I located the statement's defining occurrence in the v1.30 HTML and read the numbered h2 heading above it. I compared both with Appendix F's § column, which v1.29 corrected.
- **Vanished:** none. Every heading the ledger cites still exists.
- **Renumbered:**
  - Props 20.1-20.3 are now Props 29.1-29.3 (§29 TA). Ledger IDs and scopes still say 20.x / "§19 TA".
  - Theorem 12.3 is replaced by Posit 12.3 (GE-THM-12-3 withdrawn, GE-POSIT-12-3 added).
- **Correct section:** about 100 rows (all of Ch. 4, 6, 10, 11; most of Ch. 5, 8, 9, 12; Defs 13.1, 13.8, 13.9; Def 14.3; Def 16.1; Ch. 18 §18.6-18.7 main statements; Ch. 19 §19.13; the v1.25 rows for §8.10b, Posit 12.3 and the V₄ rows).

**58 rows cite a section that is wrong for v1.30** (ledger → v1.30):

| ledger rows | ledger § | v1.30 § |
|---|---|---|
| GE-AXIOM-5-1 | 5.3 | 5.5 |
| GE-DEF-5-2 | 5.2 | 5.3 |
| GE-DEF-5-7 | 5.6 | 5.7 |
| GE-DEF-8-10 | 8.6 | 8.7 |
| GE-DEF-9-1 | 9.4 | 9.8 |
| GE-COR-A-1, GE-LEMMA-A-2, GE-LEMMA-A-3, GE-THM-A-1, GE-PROP-A-2 | "11 TA" | 12 TA |
| GE-DEF-13-2 | 13.2 | 13.4 |
| GE-DEF-13-3 | 13.3 | 13.6 |
| GE-DEF-13-4 | 13.4 | 13.6 |
| GE-DEF-13-5, GE-DEF-13-6 | 13.5 | 13.7 |
| GE-DEF-13-7 | 13.6 | 13.7 |
| GE-PROP-13-1 | 13.3 | 13.4 |
| GE-PROP-13-2, -13-3, -13-4, GE-THM-13-1 | "12 TA" | 13 TA |
| GE-DEF-14-1, GE-DEF-14-2 | 14.2 | 14.3 |
| GE-DEF-14-4 | 14.5 | 14.6 |
| GE-PROP-14-1 | 14.3 | 14.5 |
| GE-PROP-14-2 | 14.3 | 14.10 |
| GE-PROP-14-3, -14-4, -14-5 | "13 TA" | 14 TA |
| GE-DEF-15-1 | 15.2 | 15.6 |
| GE-DEF-15-2, GE-PROP-15-1 | 15.3 | 15.7 |
| GE-PROP-15-2 | 15.4 | 15.10 |
| GE-PROP-15-3, -15-4, -15-5 | "14 TA" | 15 TA |
| GE-DEF-16-2, GE-PROP-16-1 | 16.4 | 16.6 |
| GE-PROP-16-2, -16-3, -16-4 | "15 TA" | 16 TA |
| GE-LEMMA-18-1, -18-2 | 18.8 | 18.7 |
| GE-PROP-18-1 … -18-4 | "17 TA" | 18 TA |
| GE-PROP-18-5 | "17 TA" | 18.7 |
| GE-DEF-19-1 | 19.5 | 19.3 |
| GE-PROP-19-1 … -19-4 | "18 TA" | 19 TA |
| GE-PROP-20-1 … -20-3 | "19 TA" | 29 TA |
| GE-THM-15-1 | "ch.15" | 15.6 |
| GE-HYSTERESIS | "§16.10/§17.10" | §17.10 only |

**Other ledger and Appendix F findings:**
- **Appendix F's Dependencies column was not renumbered in v1.29** (only the § column was):
  - Prop 13.1 "Defs 12.1–12.2"; Prop 14.2 "Defs 13.1–13.2";
  - Prop 15.1 and Prop 15.4 "Defs 14.1–14.2"; Prop 15.2 "Defs 14.1, 11.2";
  - Prop 19.2 "Defs 18.1, 14.1"; Def 13.6 "Defs 12.5, 8.11" (there is no Def 12.5);
  - Lemma 9.1 "Axiom A1–A3" (E3).
  - These read as v1.24 numbers. Read literally, they change which Conditional Theorems are "conditional on a conjecture". I applied the text (U6, U9).
- **Rows missing** for statements in my scope:
  - tagged in the text: Prop 8.5 ("[Proved.]", proof in question), Defs 8.12/8.13 (in Appendix F but not in the ledger), Def 11.5, Thm 11.1b, Cor 12.1;
  - untagged: Defs 14.5, 14.6;
  - the ch5 Technical Appendix Defs A.1-A.6;
  - the falsified angular-contestedness claim and the null interference test.
  - Label collision: "Definition A.1" names two different definitions (§5 TA and §9 TA); GE-DEF-A-1 is the §9 one.
- **Ledger class vs Appendix F:**
  - GE-LEMMA-9-1-V4: class `proved`, Appendix F "Conditional Theorem".
  - GE-PROP-A-2-V4: class `proved`, author_status "Restated", Appendix F "Conditional Theorem".
  - Both STAY either way.
- **History entries still due** (CHANGES-v1.29/1.30): GE-THM-15-1, GE-HARM-CONSERVATION, GE-THM-21-4. GE-THM-15-1 already has its v1.29 entry; GE-HARM-CONSERVATION has a v1.29 entry for the renamed titles.

## 6. Notes for the move

1. **Splitting Chapter 13.**
   - Moving V10-V22 leaves Defs 13.5/13.6 (STAY) with no home. They extend §12.4 and §8.8 and could go there.
   - Anything that cites Ch. 13 needs a pointer or must go with it:
     - Ch. 1: both Orch-OR paragraphs, plus "Stratified Quantum Normative Dynamics (Chapter 13) formalizes this with the Klein four-group V₄", which misattributes V₄ (it is in Ch. 8/12);
     - Ch. 3 (V3); §17.5 and the §17.8 rows for interference, tunneling and entanglement;
     - §19.10 L1 (U15); §19.13 Proposal 4 ("the classical analogue of quantum tunneling");
     - App. C Study 2 (C.5: "Confirms QND"); App. D.2 Step 2 "The Penumbral Zone (Quantum Aspect)" and the D.6 row "Quantum superposition"; App. E E.1 Objection 1 and E.3 (iv);
     - Preface status list; §29.1, §29.6, §29.14; §30.3 item 6; Appendix F rows for Defs 13.1-13.9, Thm 13.1, Props 13.1-13.4.
   - The ruling on interference (U12) decides whether parts of §13.5 and §13.10 are ERRATA rather than V15.
2. **The harm ruling (U4) reaches far:**
   - Def 12.2 and Thm 12.1 are STAY-class in the ledger, and Axiom A4 posits "exactly one independent continuous conserved quantity — harm magnitude".
   - Prop 15.2 ("Harm Survives Contraction") and §15.10, §18.8, §30.2 and the Core Objects Theorem 12.1 row all inherit the wording.
   - App. E E.6 already gives a wording the author could reuse: "does not say that harm is 'really' conserved like energy; it says that if the BIP holds and the Lagrangian is C², then a conserved quantity exists".
3. **The records of losses disagree on the count:**
   - §17.0.2 lists "three predictions" (SU(2), D₄, hysteresis).
   - §17.7 and §29.13 say "two auxiliary predictions were falsified".
   - §30.4 gives two plus "four more" (D₄, schism, angular contestedness, completeness).
   - §17.7 also says "None of the six core falsifications listed above has occurred" after listing five.
   - The ERRATA record should be one list.
4. **Open mathematical findings** (notes/2026-11-25 §8; CHANGES-v1.28 to v1.30, "Open, for the author"):
   - Prop 8.5(i), tagged "[Proved.]";
   - Prop 8.1 Step 2;
   - MORAL-PATHFIND's NP-hardness, which is the second clause of Thm 11.2 (GE-THM-11-2) and is repeated at the end of §10.7.
   - Under the rules these STAY, because the volume presents proofs. If the author rules a proof fails, the statement becomes a V15 candidate (no derivation) or ERRATA.
5. **Build residues from the docx→HTML conversion.** These are not content candidates, but any move should fix or carry them:
   - stray inline math at paragraph ends: §13.5 (E11), §17.13 ("6.3\sigma"), §30.5 ("\times 6.3\sigma");
   - lost numbers: §9.7 table "% cross-lingual transfer" and "–87% across contexts"; Core Objects "-dimensional Whitney-stratified space";
   - §17 TA "Statistical Reporting", set as a math span.
6. **Cross-reference and number conflicts** met while reading (not candidates):
   - §12.3 "100% correlative symmetry rate (§17.3)" vs §12.8 / §17.3 "87% / 82%";
   - §19.8 "Seventy years of naturalistic moral reasoning data" vs 20,034 letters over 1985-2017 (elsewhere 20,030); §19.8 calls the EM-DAG a demonstration although §19.1 says it was retired;
   - §17.10a cites the 99.8% as "reported in §17.8" (it is in §17.10) and within-language results "in §17.6";
   - App. B "Chapter 18.6" for DEME; App. E E.1 "Chapter 18.7" and E.4 "Section 11 of the main text"; Ch. 1 "The book has six parts"; §17.0.6 "Safety Reduction (§18.9.5)" (it is §18.7); §17.0.7 "Public Artifact Plan (§17.10)" (it is in the Ch. 17 TA);
   - App. C Study 2: "challenge the quantum normative dynamics model of Chapter 12".
7. **The tag scheme's own claims are not met.**
   - §17.0.2 still says "Every claim in this book carries one of four tags". v1.29 corrected the equivalent sentences in Ch. 1, App. E and App. F, but not this one.
   - The Preface says "The reader who encounters an untagged passage … may assume it is expository narrative connecting tagged results". Most V15 and UNCLEAR rows above are untagged.
8. **Thiele (2026, unpublished).**
   - §17.10a keeps the title "Independent Replication" (owner decision, v1.25).
   - Its figures carry weight elsewhere: §19.13 "Empirical support" (V24), the Part VI intro's "Chapter 17 demonstrated that Ψ can be empirically calibrated … F₁ = 0.74–0.91", and the §17.7a table row (CHANGES-v1.29 open item 9).
   - When the move rewords these, the unpublished status travels with them.
9. **Part VI boundary.**
   - The Part VI intro page ("Methodological Notes for Domain Applications") belongs with Part VI. I classified only the summaries of Part VI that sit in core files (U18).
   - The Part VI intro also asserts "achieving sub-second inference on standard hardware" with no source; I left that to the Part VI inventory.
10. **Not covered:**
    - Chapters 2, 4, 6, 7, 9, 14, 15, 16, 18 and Appendices A, B, D were scanned, not read in full. A paragraph-level speculative claim there with none of the scanned words would be missed.
    - The words `might`, `could be` and `suggests` were not scanned.
    - The first three sections of Ch. 1 were not read.
    - Below-unit material noted while reading and not listed:
      - §10.7 "Moral interpretation" of geodesic deviation ("societies tend to agree that slavery is wrong — a region of strong positive curvature");
      - §10.9 "Temporal discounting as metric curvature";
      - §15.9 phenomenology of contraction ("This is the geometric content of Aristotle's phronesis");
      - §17.10a "Significance for the Framework" ("upgrades the BIP from a statistical regularity to a structural property").
