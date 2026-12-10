# Sweep #28319 — Five antipodal points and the illumination of a three-dimensional convex body (`arXiv:2612.08811`, Cycle #3193)

- **Date:** 2026-12-10
- **Paper:** *Five antipodal points and the illumination of a three-dimensional convex body*, `arXiv:2612.08811` (`Metric Geometry / Combinatorics (math.MG; math.CO)`)
- **Contribution:** [#25448 — `contributions/2026-12-10_five_antipodal_illumination/NOTE.md`](../contributions/2026-12-10_five_antipodal_illumination/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28224` | **Verifier SHA-256:** `49283caaa0b3cf008e5c52bbef30c1ba489eb4bbae2abe50088a59c2efc2e6bc`
- **Verification:** **CLEAN PASS** — `python -W error verify_five_antipodal_illumination.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true FiveAntipodalIllumination.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q 3D convex-geometry suites confirming antipodal-illumination regimes a in {5,6,7,8}, Radon simplex intersection (1/6,1/6,1/6), and slab/sector inequalities
- Formalized 20 Init-only Lean 4.36.0 theorems including antipodal_seven_forced, radon_weights_sum_one, and coplanar_lower_upper_trans (ALL_ZERO_BAD)
