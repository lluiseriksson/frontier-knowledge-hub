# Sweep #24220 — Boundary measurements and unique continuation for scalar Holder conductivities (`arXiv:2612.10207`, Cycle #2654)

- **Date:** 2026-12-09
- **Paper:** *Boundary measurements and unique continuation for scalar Holder conductivities*, `arXiv:2612.10207` (`Analysis of PDEs, Unique Continuation & Inverse Conductivities (math.AP)`)
- **Contribution:** [#21889 — `contributions/2026-12-09_holder_conductivity_bootstrap_bounds/NOTE.md`](../contributions/2026-12-09_holder_conductivity_bootstrap_bounds/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24125` | **Verifier SHA-256:** `544e75548836e3bb2f123adf37f86ef35f6e891fd74b696caf0566363547d187`
- **Verification:** **CLEAN PASS** — `python -W error verify_holder_conductivity_bootstrap_bounds.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true HolderConductivityBootstrapBounds.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q quadratic bracket 13/17 < alpha_* < 14/17 (529 < 536 < 576), regularity gain p = 4*alpha - 3 > 0, and Alessandrini energy gap checks
- Formalized 20 Init-only Lean 4.36.0 theorems including boot_poly_sign_at_brackets, reg_gain_pos_above_three_quarters, and aless_exact_gap_identity (ALL_ZERO_BAD)
