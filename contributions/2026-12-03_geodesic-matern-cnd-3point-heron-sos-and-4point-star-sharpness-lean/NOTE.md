# Geodesic Matern Kernels (prop:window): Constructive Lean 4 Universal 3-Point CND for d and d^2 (Heron SOS) & Sharp 4-Point Star K_{1,3} Counterexample

- **Original Paper:** Zhaohui Li, [arXiv:2612.02198](https://arxiv.org/abs/2612.02198)
- **Date (UTC):** 2026-12-03T01:47:29Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7e36fd805a0d37c5`), Lean 4.36.0 `4/4` (`0 Classical.choice`)
- **Files:** [`src/verify_geodesic_matern_cnd.py`](src/verify_geodesic_matern_cnd.py), [`lean/GeodesicMaternCND.lean`](lean/GeodesicMaternCND.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhaohui Li ([arXiv:2612.02198](https://arxiv.org/abs/2612.02198), `prop:window`) investigates geodesic Matérn kernels and conditionally negative definite (CND) metrics, showing how squared-distance CND breaks down on general metric spaces.

## Our Verified Contribution

1. **Universal 3-Point Metric CND for Both `d` & `d^2` (Heron-SOS) + Sharp `n=4` Star Witness (Lean 4 `4/4`, `0 Classical.choice`):** Proves constructively: (a) for EVERY 3-point semimetric, `2 ∑ c_i c_j d_{ij} = -((d12+d13-d23)c1^2 + (d12+d23-d13)c2^2 + (d13+d23-d12)c3^2) <= 0`; (b) via the exact Heron discriminant sum-of-squares identity, `d^2` is ALSO universally CND on EVERY 3-point metric space; and (c) on the 4-point star tree `K_{1,3}` with zero-sum weights `(-3, 1, 1, 1)`, `q(d^2) = +6 > 0` while `q(d) = -6 < 0`, proving `n = 4` is the exact minimum counterexample size!
2. **4,655-Check 3-Point CND & `K_{1,3}` Witness Audit (Python `0/0/0`):** Audits 4,655 3-point metric spaces for both `d` and `d^2` CND plus the exact `K_{1,3}` `q(d^2)=+6` counterexample.
