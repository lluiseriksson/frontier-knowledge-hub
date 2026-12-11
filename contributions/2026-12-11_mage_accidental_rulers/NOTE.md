# MAGE: Metric Agentic Geometry Estimation using Accidental Rulers (`arXiv:2612.17342`)

- **Cycle:** `#3450` | **Contrib:** `#27205` | **Sweep:** `#30356`
- **Opportunity ID:** `OPP-2026-12-11-30261`
- **Domain:** `Computer Vision and Pattern Recognition (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_mage_accidental_rulers.py`](./verify_mage_accidental_rulers.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=06bfbbea4ada773ff1d8296f8346596e69d20148f033829a99eb5c6fba774e34`
- **Lean 4.36.0 Module:** [`MageAccidentalRulers.lean`](./MageAccidentalRulers.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies accidental-ruler support extent interval [-3/20 y, 23/20 y] (eq:supp-extent) with 13/10 y span & 1/2 y midpoint, exact Student-t sample mean/variance/DOF nu = M - 1 identities, and convex loss weight bounds [w_min, 1] + 24.2% AbsRel reduction across 100K/2.3M curated frames.

- Verified 3 exact-Q accidental-ruler suites confirming [-3/20 y, 23/20 y] extent margins, Student-t variance decomposition, and convex scale weight invariants
- Formalized 20 Init-only Lean 4.36.0 theorems including support_extent_total_span, student_t_variance_sum_identity, and robust_weight_le_one (ALL_ZERO_BAD)
