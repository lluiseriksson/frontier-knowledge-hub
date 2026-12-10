# Sweep #25725 — Globally least-area Seifert surfaces for hyperbolic links (`arXiv:2612.09825`, Cycle #2824)

- **Date:** 2026-12-10
- **Paper:** *Globally least-area Seifert surfaces for hyperbolic links*, `arXiv:2612.09825` (`Low-Dimensional & Hyperbolic Topology, Least-Area Seifert Surfaces (math.GT)`)
- **Contribution:** [#23214 — `contributions/2026-12-10_hyperbolic_least_area_seifert_surfaces/NOTE.md`](../contributions/2026-12-10_hyperbolic_least_area_seifert_surfaces/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-25630` | **Verifier SHA-256:** `3004f09899efecfec40951fd08f96445dce6aa04ac67c5c0bf2fd24b50b6792b`
- **Verification:** **CLEAN PASS** — `python -W error verify_least_area_seifert.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true HyperbolicLeastAreaSeifert.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering Gauss-Bonnet genus doubling limits, thrice-punctured sphere / pretzel link area 2*pi, and cusp e^{-2t} isoperimetric scaling
- Formalized 20 Init-only Lean 4.36.0 theorems including absChi_knot, genus_star_upper_from_area, and cusp_area_length_ratio_invariance (ALL_ZERO_BAD)
