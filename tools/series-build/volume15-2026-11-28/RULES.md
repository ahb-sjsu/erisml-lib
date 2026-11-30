# Volume 15 inventory: the rules (2026-11-28)

The owner asked (2026-11-28) to split *Geometric Ethics*, to fold its domain chapters into
the series volumes of the same domain, and to move speculative material from Ethics and the
other volumes into a new fifteenth volume, provisionally *Geometric Conjectures*. The owner
approved building an inventory first ("yes, please proceed as you recommend"). **The
inventory changes no book.** It lists, for every candidate passage, where it would go and
what the move touches. These rules decide each case.

## Units

Classify the largest unit that qualifies as a whole. A whole chapter when the whole chapter
qualifies, otherwise a section (one heading level), otherwise one labelled statement (a
numbered conjecture, proposition, prediction or hypothesis). Never single sentences, except
a labelled statement that is one sentence.

## Dispositions

- **STAY.** Kept in its volume.
  - Formal results with a complete proof in the series, or in a cited paper of the
    programme that contains the proof (decision S1). A statement whose proof is incomplete
    is relabelled a conjecture (decision S5).
  - Measured results on real data, sealed or not (say which).
  - The framework's own definitions, axioms and modeling choices. A volume's posited
    framework is its subject and does not move because it is posited.
  - Worked examples that illustrate definitions, method descriptions, history,
    related work.
  - Open-problem lists. They are questions, not claims. A conjecture stated inside one is
    listed separately under V15.
  - Predictions with a sealed registration, run or not. They belong to the volume's test
    programme.
- **V15.** Moves to Volume 15. A statement qualifies when all three hold:
  1. it claims something about its domain or the world beyond the framework's definitions;
  2. it has neither a derivation in the series nor a measurement behind it;
  3. it is neither withdrawn nor refuted.
  Typical forms are a labelled conjecture or proposal, material the volume itself labels
  "domain analogy" or "speculative extension", an untested prediction with no
  registration, an analogy stated as an identity ("X *is* curvature", "the Fall *is* an
  impossibility result"), and an extrapolation from one domain to another.
- **HOME:<volume>.** A chapter or section whose subject is another volume's domain. It
  folds into that volume as a merge. Record the target chapters it overlaps, the claims
  that agree, and the claims that conflict (definitions, numbers, statuses). A passage
  that would be V15 by the rule above is marked V15 even inside a HOME chapter, so a domain
  chapter can split between HOME and V15.
- **ERRATA.** A withdrawn or refuted statement still in the text. It stays in its home
  volume's record of losses or errata and never goes to V15. Say whether the text already
  marks it.
- **SIMULATED.** A result from a fictional, simulated or illustrative case presented as
  evidence. It is marked as simulated where it stands. If it illustrates a V15 claim it
  travels with that claim, marked (decision S4). Say whether the text already marks it.
- **UNCLEAR.** The text does not decide it. Say what would decide it (usually a ruling by
  the author, or a ledger row).

## Exit rule (for the volume itself, recorded now)

A V15 conjecture that later gets a derivation or a measurement moves back to its home
volume, and so does a prediction once a registration of it is sealed (decision S2). A refuted
one goes to its home volume's record of losses. Decisions S1 to S7 are in
[`DECISIONS-S1-S7.md`](DECISIONS-S1-S7.md).

## Ledgers

Three volumes keep claim ledgers. Cite the row and its class for every candidate in them.
The disposition must agree with the row, or the disagreement is reported.

- *Geometric Ethics*: `ledger/claims/*.json` (PE-CLS-1.0, 245 rows; the `evidence[].author_status`
  field) and Appendix F. "Conjecture/Proposal" and "untested prediction" are V15
  candidates. "Modeling Axiom", "Formal Definition" and "Modeling choice" are STAY.
  "Proved" is STAY. "Conditional Theorem" is STAY unless its condition is itself a
  conjecture, then UNCLEAR. "untagged" rows (all of Part VI) are classified from the text.
  Class `refuted` or `withdrawn` is ERRATA.
- *Geometric Cognition*: `claims/` and its PROTOCOL.
- *Geometric Observation*: `claims/LEDGER.md`. `[proved]`, `[demonstrated]`,
  `[replicated]`, `[predicted]` and `[exploratory]` are STAY (each has a derivation, a
  numerical check or a measurement). `[refuted]` and `[void]` are ERRATA.
- *Geometric Aesthetics* also keeps a status ledger (rows such as F14.2 "Verified"); the
  survey found it after these rules were written. Its rows are cited in that report.

These rules leave several cases to the author (for example whether a proof in a program
paper outside the series counts as "a derivation in the series", and how Cognition's
`[posited]` class splits). They are collected as rulings S1 to S15 in `INVENTORY.md`.
Until ruled, the inventory marks such cases UNCLEAR or states the reading it used.

## What each candidate row records

| field | content |
|---|---|
| volume | series volume |
| file | path in the volume repo |
| where | section heading, and line range for markdown sources |
| unit | chapter, section or statement |
| label | the label the text gives it now, quoted exactly, or "none" |
| ledger | row ID and class, or "no ledger" |
| disposition | STAY is not listed; one of V15, HOME:<volume>, ERRATA, SIMULATED, UNCLEAR |
| clause | the rule clause that decides it |
| words | approximate size of the unit |
| depends | what the unit needs from its volume (definitions, earlier chapters) and what in the volume cites it |
| note | anything the move must handle |

## Coverage

Each report says which files were read in full and which were scanned, and with which
search patterns. A report never claims coverage it does not have.
