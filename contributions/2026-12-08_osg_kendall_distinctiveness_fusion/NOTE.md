# OSG: Training-Free Objectness, Semantics, and Geometry Fusion for Zero-Shot Referring Expression Comprehension (`arXiv:2612.11259`)

- **Cycle:** `#2210` | **Contrib:** `#18876` | **Sweep:** `#20662`
- **Opportunity ID:** `OPP-2026-12-08-20692`
- **Domain:** `Zero-Shot Referring Expression Fusion & Rank Concordance (cs.CV, cs.AI)`
- **Python Verifier (`-W error`):** [`verify_osg_kendall_distinctiveness_fusion.py`](./verify_osg_kendall_distinctiveness_fusion.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=53b0194f28c66fc4e43a83315323690f4ea54a1b597b0b042b1d1c6bd639f4e3`
- **Lean 4.36.0 Module:** [`lean/OsgKendallDistinctivenessFusion.lean`](./lean/OsgKendallDistinctivenessFusion.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies candidate score distinctiveness D_m = max s - mean s >= 0, shift invariance, and Kendall rank independence bounds.

- Verified 3 exact-Q multi-cue referring box tables confirming distinctiveness >= 0 and normalized Kendall tau independence in [0, 1]
- Formalized 20 Init-only Lean 4.36.0 theorems including distinct3_nonneg, distinct3_shift, and pairCount_pos (ALL_ZERO_BAD)
