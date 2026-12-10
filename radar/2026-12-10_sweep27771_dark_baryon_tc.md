# Sweep #27771 — Can Dark Baryons Explain Subthreshold 99mTc Production? (`arXiv:2612.09063`, Cycle #3090)

- **Date:** 2026-12-10
- **Paper:** *Can Dark Baryons Explain Subthreshold 99mTc Production?*, `arXiv:2612.09063` (`High Energy Physics Phenomenology (hep-ph)`)
- **Contribution:** [#24980 — `contributions/2026-12-10_dark_baryon_tc/NOTE.md`](../contributions/2026-12-10_dark_baryon_tc/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27676` | **Verifier SHA-256:** `e4924da42e72f99b22b633281749680bc7ad28a4c64be433bae0ff87983efa2c`
- **Verification:** **CLEAN PASS** — `python -W error verify_dark_baryon_tc.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true DarkBaryonTcThreshold.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q nuclear-kinematic suites confirming subthreshold energy shift monotonicity for Delta > 0, Mandelstam s threshold identity, and D vs 2*chi mass deficits
- Formalized 20 Init-only Lean 4.36.0 theorems including threshold_quadratic_expansion, mandelstam_threshold_match, and subthreshold_deficit_lowers_energy (ALL_ZERO_BAD)
