# Globally least-area Seifert surfaces for hyperbolic links (`arXiv:2612.09825`)

- **Cycle:** `#2824` | **Contrib:** `#23214` | **Sweep:** `#25725`
- **Opportunity ID:** `OPP-2026-12-10-25630`
- **Domain:** `Low-Dimensional & Hyperbolic Topology, Least-Area Seifert Surfaces (math.GT)`
- **Python Verifier (`-W error`):** [`verify_least_area_seifert.py`](./verify_least_area_seifert.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=3004f09899efecfec40951fd08f96445dce6aa04ac67c5c0bf2fd24b50b6792b`
- **Lean 4.36.0 Module:** [`lean/HyperbolicLeastAreaSeifert.lean`](./lean/HyperbolicLeastAreaSeifert.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies knot area-genus doubling g_0 <= g_* <= 2*g_0 - 1 (g_0=1..6), pair-of-pants exact area 2*pi (chi=-1), and cusp isoperimetric invariance 7/9.

- Verified 3 exact-Q suites covering Gauss-Bonnet genus doubling limits, thrice-punctured sphere / pretzel link area 2*pi, and cusp e^{-2t} isoperimetric scaling
- Formalized 20 Init-only Lean 4.36.0 theorems including absChi_knot, genus_star_upper_from_area, and cusp_area_length_ratio_invariance (ALL_ZERO_BAD)
