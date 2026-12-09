# Sweep #22137 — Information-Theoretic Lower Bounds for Community Detection from Aggregated Relational Data (`arXiv:2612.10942`, Cycle #2350)

- **Date:** 2026-12-09
- **Paper:** *Information-Theoretic Lower Bounds for Community Detection from Aggregated Relational Data*, `arXiv:2612.10942` (`Aggregated Relational Data Community Detection (stat.ME, math.ST)`)
- **Contribution:** [#20086 — `contributions/2026-12-09_ard_community_calib_bound/NOTE.md`](../contributions/2026-12-09_ard_community_calib_bound/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22167` | **Verifier SHA-256:** `f82ca0ab66667f1989000a5088b0d8a001f220a9df6f1976f8ca9f49e0507421`
- **Verification:** **CLEAN PASS** — `python -W error verify_ard_community_calib_bound.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ArdCommunityCalibBound.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q ARD proxy calibration, c_V = 1/(16*(1+U_V)), and moment tail ratio checks
- Formalized 20 Init-only Lean 4.36.0 theorems including proxySlackSq_nonneg, cvDenom_ge_sixteen, and tailQuad_ge_xSq (ALL_ZERO_BAD)
