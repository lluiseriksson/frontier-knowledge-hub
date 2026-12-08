# Sweep #19889 — Pesin's entropy formula for non-smooth maps and flows (`arXiv:2612.11268`, Cycle #1882)

- **Date:** 2026-12-08
- **Paper:** *Pesin's entropy formula for non-smooth maps and flows*, `arXiv:2612.11268` (`Regular Lagrangian Flows & Ergodic Theory (math.AP)`)
- **Contribution:** [#18393 — `contributions/2026-12-08_non_smooth_pesin_entropy_formula/NOTE.md`](../contributions/2026-12-08_non_smooth_pesin_entropy_formula/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19919` | **Verifier SHA-256:** `d0f2d38ccfeb27603bc43e3aac2b4de1e4cadfa340b1981edb7ee69dd854ce4f`
- **Verification:** **CLEAN PASS** — `python -W error verify_non_smooth_pesin_entropy_formula.py` -> `CHECKS=31`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true NonSmoothPesinEntropyFormula.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Q divergence-free Lyapunov balances, W^{1+theta} regularity index margins theta' < theta, and hyperbolic SL(2,Z) torus matrix discriminants
- Formalized 20 Init-only Lean 4.36.0 theorems for SL(2,Z) unit determinants, positive hyperbolic discriminants k^2(k^2+4), and divergence-free Lyapunov balance (ALL_ZERO_BAD)
