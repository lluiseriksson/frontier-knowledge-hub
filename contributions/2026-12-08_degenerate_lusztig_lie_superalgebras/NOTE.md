# Degenerate Lusztig Integral Forms for Basic Classical Lie Superalgebras (`arXiv:2612.11459`)

- **Cycle:** `#1816` | **Contrib:** `#18327` | **Sweep:** `#19823`
- **Opportunity ID:** `OPP-2026-12-08-19853`
- **Domain:** `Quantum Algebra & Lie Superalgebras (math.RT)`
- **Python Verifier (`-W error`):** [`verify_degenerate_lusztig_lie_superalgebras.py`](./verify_degenerate_lusztig_lie_superalgebras.py) — `CHECKS=28`, `OVERALL: ALL PASS`, `CERT_SHA256=1dd213f3c80bda8a9ffc74b9f04119d5b8c78fe08366220299f73160afa2cc35`
- **Lean 4.36.0 Module:** [`lean/DegenerateLusztigLieSuperalgebras.lean`](./lean/DegenerateLusztigLieSuperalgebras.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Constructs braid-invariant modified integral forms over A with signed exchange automorphisms varpi_p^2(z) = (-1)^{p(gamma)} z, idempotent inversion 1_mu -> 1_{-mu}, and parity-lift invariance.

- Verified exact Z_2-graded exchange signs varpi_p^2 = (-1)^{p(gamma)}, four-fold trivialization, even parity-lift shift cancellation, and idempotent weight symmetry
- Formalized 20 Init-only Lean 4.36.0 theorems for idempotent inversion, mod-2 parity invariance under 2k-shifts, and (-1)^{p} super-exchange involutions (ALL_ZERO_BAD)
