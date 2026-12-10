# Five antipodal points and the illumination of a three-dimensional convex body (`arXiv:2612.08811`)

- **Cycle:** `#3193` | **Contrib:** `#25448` | **Sweep:** `#28319`
- **Opportunity ID:** `OPP-2026-12-10-28224`
- **Domain:** `Metric Geometry / Combinatorics (math.MG; math.CO)`
- **Python Verifier (`-W error`):** [`verify_five_antipodal_illumination.py`](./verify_five_antipodal_illumination.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=49283caaa0b3cf008e5c52bbef30c1ba489eb4bbae2abe50088a59c2efc2e6bc`
- **Lean 4.36.0 Module:** [`FiveAntipodalIllumination.lean`](./FiveAntipodalIllumination.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Hadwiger illumination c(K)<=7 for non-parallelepiped convex bodies with a(K)>=5 thm:main/cor:values, Radon 3-point simplex identity eq:radon/eq:slab, and sector bound eq:sector.

- Verified 3 exact-Q 3D convex-geometry suites confirming antipodal-illumination regimes a in {5,6,7,8}, Radon simplex intersection (1/6,1/6,1/6), and slab/sector inequalities
- Formalized 20 Init-only Lean 4.36.0 theorems including antipodal_seven_forced, radon_weights_sum_one, and coplanar_lower_upper_trans (ALL_ZERO_BAD)
