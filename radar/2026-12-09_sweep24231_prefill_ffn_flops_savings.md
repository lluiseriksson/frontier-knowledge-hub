# Sweep #24231 — Prefill Does Not Need the Full FFN (`arXiv:2612.10178`, Cycle #2665)

- **Date:** 2026-12-09
- **Paper:** *Prefill Does Not Need the Full FFN*, `arXiv:2612.10178` (`Computation and Language & Machine Learning, FFN Sparsity (cs.CL, cs.LG)`)
- **Contribution:** [#21900 — `contributions/2026-12-09_prefill_ffn_flops_savings/NOTE.md`](../contributions/2026-12-09_prefill_ffn_flops_savings/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24136` | **Verifier SHA-256:** `c6359c763636a403b56e7e56d595522428e9c06af4e461fac3daf4e51133f4ee`
- **Verification:** **CLEAN PASS** — `python -W error verify_prefill_ffn_flops_savings.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PrefillFfnFlopsSavings.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q FFN FLOPs savings equations S_FFN = (1 - omega/P)*(1 - rho_bar) and nonnegative layer-adaptive/uniform regularizers
- Formalized 20 Init-only Lean 4.36.0 theorems including cost_identity, slim_le_full, and uniform_ge_half_adaptive_2 (ALL_ZERO_BAD)
