# Sweep #24216 — Complex saddles and near-extremal limits of Kerr--Newman--AdS4 black holes (`arXiv:2612.10214`, Cycle #2650)

- **Date:** 2026-12-09
- **Paper:** *Complex saddles and near-extremal limits of Kerr--Newman--AdS4 black holes*, `arXiv:2612.10214` (`High Energy Physics - Theory & General Relativity (hep-th, gr-qc)`)
- **Contribution:** [#21885 — `contributions/2026-12-09_kerr_newman_ads_extremal_limit/NOTE.md`](../contributions/2026-12-09_kerr_newman_ads_extremal_limit/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24121` | **Verifier SHA-256:** `b695e612c138529946a89e9249ef3c109ca85751a6817fd8db5f2245883ac363`
- **Verification:** **CLEAN PASS** — `python -W error verify_kerr_newman_ads_extremal_limit.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true KerrNewmanAdsExtremalLimit.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q KN-AdS4 ADM mass-charge-spin identity, Delta_R(r_+) = 0 horizon root, and Schwarzschild-AdS4 lower bound checks
- Formalized 20 Init-only Lean 4.36.0 theorems including mass_num_pos, horizon_delta_zero_iff, and subextremal_spin_strict_drop (ALL_ZERO_BAD)
