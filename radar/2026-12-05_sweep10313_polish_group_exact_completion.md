# Sweep #10313 — Exact Completion of Polish Groups & Approximately Multiplicative Borel Lifts (`arXiv:2608.13693`, Cycle #761)

- **Date:** 2026-12-05
- **Paper:** *The exact completion of the category of Polish groups and approximately multiplicative lifts*, `arXiv:2608.13693` (`Polish Groups, Exact Categories & Approximate Homomorphisms`)
- **Contribution:** [#9851 — `contributions/2026-12-05_polish_group_exact_completion/NOTE.md`](../contributions/2026-12-05_polish_group_exact_completion/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10343` | **Lemma ID:** `LEM-2026-12-05-333316120`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_polish_group_exact_completion.py`, `-W error`, 5763 exact four-corner/S_3/lifted-graph checks, sha256 `e3e409608865f46f35521b9a338ce3b7f69f51e7e7263aa6e936f302b8896cab`) + Lean 4.36.0 (`PolishGroupExactCompletion.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `e3e409608865f46f35521b9a338ce3b7f69f51e7e7263aa6e936f302b8896cab`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Exact completion (`thm:main-completion`): identifies Ex(P) ~= PC via lifted graph Polish subgroups in G x H.
- Four-corner identity (`Theorem:approximately-multiplicative-lift`): rectangular fusion yields dg(x,y) = f(a)^{-1} A_x R_x B_y R_x^{-1} E_{x,y}^{-1} f(a).
- Locally compact corollaries: unconditional approximately multiplicative Borel lifts whenever target kernel M is locally compact.
