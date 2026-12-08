# Sweep #19823 — Degenerate Lusztig Integral Forms for Basic Classical Lie Superalgebras (`arXiv:2612.11459`, Cycle #1816)

- **Date:** 2026-12-08
- **Paper:** *Degenerate Lusztig Integral Forms for Basic Classical Lie Superalgebras*, `arXiv:2612.11459` (`Quantum Algebra & Lie Superalgebras (math.RT)`)
- **Contribution:** [#18327 — `contributions/2026-12-08_degenerate_lusztig_lie_superalgebras/NOTE.md`](../contributions/2026-12-08_degenerate_lusztig_lie_superalgebras/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19853` | **Verifier SHA-256:** `1dd213f3c80bda8a9ffc74b9f04119d5b8c78fe08366220299f73160afa2cc35`
- **Verification:** **CLEAN PASS** — `python -W error verify_degenerate_lusztig_lie_superalgebras.py` -> `CHECKS=28`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true DegenerateLusztigLieSuperalgebras.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Z_2-graded exchange signs varpi_p^2 = (-1)^{p(gamma)}, four-fold trivialization, even parity-lift shift cancellation, and idempotent weight symmetry
- Formalized 20 Init-only Lean 4.36.0 theorems for idempotent inversion, mod-2 parity invariance under 2k-shifts, and (-1)^{p} super-exchange involutions (ALL_ZERO_BAD)
