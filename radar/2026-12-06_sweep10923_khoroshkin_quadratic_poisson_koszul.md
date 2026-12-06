# Sweep #10923 — Twisted-Associative Koszulness Criterion & Koszulity of the Quadratic Poisson Properad (`arXiv:2601.13921`, Cycle #926)

- **Date:** 2026-12-06
- **Paper:** *The properad of quadratic Poisson structures is Koszul*, `arXiv:2601.13921` (`Properads, Dioperads & Koszul Duality for Quadratic Poisson Structures`)
- **Contribution:** [#10374 — `contributions/2026-12-06_khoroshkin_quadratic_poisson_koszul/NOTE.md`](../contributions/2026-12-06_khoroshkin_quadratic_poisson_koszul/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-10953` | **Lemma ID:** `LEM-2026-12-06-333316285`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_khoroshkin_quadratic_poisson_koszul.py`, `-W error`, 1377 exact properad multi-grafting genus and Fraction Koszul functional reversion checks, sha256 `73c96d213481e84b603922f885a417f86546698f4b9da7872af70accae3acb75`) + Lean 4.36.0 (`KhoroshkinQuadraticPoissonKoszul.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `73c96d213481e84b603922f885a417f86546698f4b9da7872af70accae3acb75`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Twisted-associative Koszulness criterion (Theorem thm::main: thm::tw::diop, thm::Prp::Tw): reduces Koszulness of properadic envelopes to quadraticity and Koszulness of marked twisted associative structures.
- Koszulity of quadratic Poisson structures (Corollary cor::QP::Koszul): resolves Merkulov's conjecture for the properad of quadratic Poisson structures.
