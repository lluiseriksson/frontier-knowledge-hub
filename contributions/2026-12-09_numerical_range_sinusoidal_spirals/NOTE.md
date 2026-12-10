# Matrices with prescribed boundaries of their numerical ranges and sinusoidal spirals (`arXiv:2612.09900`)

- **Cycle:** `#2784` | **Contrib:** `#22804` | **Sweep:** `#25240`
- **Opportunity ID:** `OPP-2026-12-09-25145`
- **Domain:** `Operator Theory & Algebraic Curves, Numerical Ranges & Sinusoidal Spirals (math.FA, math.RA)`
- **Python Verifier (`-W error`):** [`verify_numerical_range_spirals.py`](./verify_numerical_range_spirals.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=4127f547f633f0651901855f2097cb03a8eb3e5c2a13ce6775116f0b4a2f25ca`
- **Lean 4.36.0 Module:** [`lean/NumericalRangeSpirals.lean`](./lean/NumericalRangeSpirals.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies projective spiral duality D(q) = -q/(q+1) involution, Jordan-2 Kippenhahn circle boundary det=0 (interior 119/144), and Jordan-3 minpoly (tr(M^2)=1).

- Verified 3 exact-Q suites covering sinusoidal spiral involution D(D(q))=q, Kippenhahn determinant vanishing on rational circle pts, and 3x3 Jordan M^3 = M/2
- Formalized 20 Init-only Lean 4.36.0 theorems including spiralDual_involutive_den, kippenhahnDet2_unit_circle, and jordan3MinPoly_odd (ALL_ZERO_BAD)
