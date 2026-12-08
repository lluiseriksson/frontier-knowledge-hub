# Sweep #19891 — Global stability of the rarefaction waves for a parabolic-elliptic system (`arXiv:2612.11250`, Cycle #1884)

- **Date:** 2026-12-08
- **Paper:** *Global stability of the rarefaction waves for a parabolic-elliptic system*, `arXiv:2612.11250` (`Nonlinear Parabolic-Elliptic PDEs (math.AP)`)
- **Contribution:** [#18395 — `contributions/2026-12-08_rarefaction_parabolic_elliptic_decay/NOTE.md`](../contributions/2026-12-08_rarefaction_parabolic_elliptic_decay/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19921` | **Verifier SHA-256:** `ae856e86a56d0d7ec5f50e6c81a295680191abeb6aeeec8eb95515458042af8a`
- **Verification:** **CLEAN PASS** — `python -W error verify_rarefaction_parabolic_elliptic_decay.py` -> `CHECKS=66`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true RarefactionParabolicEllipticDecay.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Q decay exponents across dimensions n=1..4 and q in [1, inf], L^1 mass conservation (exp=0), Riesz-Thorin q=2 half-rate, and alpha=3/2 vs 2 rates
- Formalized 20 Init-only Lean 4.36.0 theorems for L^1 zero-decay conservation, fractional-vs-Laplacian exponent gaps, and monotone time powers (ALL_ZERO_BAD)
