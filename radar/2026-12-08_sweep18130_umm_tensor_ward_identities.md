# Sweep #18130 — Tensor Diagrams, Ward Identities & BGW-IZ Gaussian Duality in U(N) Models (`arXiv:2612.07961`, Cycle #1458)

- **Date:** 2026-12-08
- **Paper:** *Tensor diagrams and Ward identities in unitary matrix models*, `arXiv:2612.07961` (`hep-th`)
- **Contribution:** [#16958 — `contributions/2026-12-08_umm_tensor_ward_identities/NOTE.md`](../contributions/2026-12-08_umm_tensor_ward_identities/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18160` | **Lemma ID:** `LEM-2026-12-08-333316817`
- **Verification:** **CLEAN PASS** — exact Q Weingarten 4-pt Ward sum, partial-matching recurrence & Wick verifier (SHA-256 `262fd76717b59f3251d25b8d5607bf6fd0e8437d3744baf8b222d1bc81ac0f7e`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Proposition 1 partial-matching expansion count `N_{r,s} = sum C(r,m)C(s,m)m!` (`N_{3,2}=13`) with exact correlator order `2*(r+s-m)`.
- Exact U(N) 4-point Weingarten contraction check (`N=2..4`) verifying unitarity Ward identity `sum_a <U_{ia}U^dag_{aj}...> = delta_{ij}<...>.
- Complex Gaussian source average connects BGW `1/(k!^2)` coefficients to IZ `1/k!` expansions via `k!` Wick pairings and Schur orthogonality.
