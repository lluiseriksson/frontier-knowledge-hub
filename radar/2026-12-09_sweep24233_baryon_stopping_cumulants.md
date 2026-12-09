# Sweep #24233 — Bayesian constraints on baryon stopping and quark deconfinement from net-proton fluctuations (`arXiv:2612.10170`, Cycle #2667)

- **Date:** 2026-12-09
- **Paper:** *Bayesian constraints on baryon stopping and quark deconfinement from net-proton fluctuations*, `arXiv:2612.10170` (`Nuclear Theory, Net-Proton Fluctuations & Baryon Stopping (nucl-th)`)
- **Contribution:** [#21902 — `contributions/2026-12-09_baryon_stopping_cumulants/NOTE.md`](../contributions/2026-12-09_baryon_stopping_cumulants/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24138` | **Verifier SHA-256:** `7fc04fccce60a4f6bcaf2346701adb49ade6370a9259706efaa29876a28cf2e2`
- **Verification:** **CLEAN PASS** — `python -W error verify_baryon_stopping_cumulants.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true BaryonStoppingCumulants.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q baryon stopping cumulant identities kappa_1..kappa_4, pair cumulants, and linear deconfinement mixing
- Formalized 20 Init-only Lean 4.36.0 theorems including kappa2_quarter_bound, kappa3_antisymmetric, and mix_between_bounds (ALL_ZERO_BAD)
