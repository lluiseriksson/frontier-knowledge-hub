# Sweep #26263 — Singularly Perturbed Choquard Equation with Dirichlet Boundary Conditions (`arXiv:2612.09533`, Cycle #2917)

- **Date:** 2026-12-10
- **Paper:** *Singularly Perturbed Choquard Equation with Dirichlet Boundary Conditions*, `arXiv:2612.09533` (`Nonlinear PDEs & Variational Analysis (math.AP)`)
- **Contribution:** [#23682 — `contributions/2026-12-10_singular_choquard_dirichlet/NOTE.md`](../contributions/2026-12-10_singular_choquard_dirichlet/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26168` | **Verifier SHA-256:** `74df3213c024851ec726b0b8c76f55cc1745f9348e1fcf66782eda13138c307b`
- **Verification:** **CLEAN PASS** — `python -W error verify_choquard_exponents.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SingularChoquardDirichlet.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering HLS subcriticality/criticality exponents, Riesz potential homogeneity scaling, and variational energy splitting identities
- Formalized 20 Init-only Lean 4.36.0 theorems including hls_critical_gap_identity, hls_window_nonempty_iff_mu_lt_4, and taylor_q2_exact_remainder (ALL_ZERO_BAD)
