# Revised nuclear charge radii of lead isotopes from improved atomic isotope-shift factors (`arXiv:2612.09964`)

- **Cycle:** `#2755` | **Contrib:** `#22775` | **Sweep:** `#25211`
- **Opportunity ID:** `OPP-2026-12-09-25116`
- **Domain:** `Atomic & Nuclear Physics, Lead Isotope-Shift King Plot Linearity (physics.atom-ph, nucl-th)`
- **Python Verifier (`-W error`):** [`verify_lead_isotope_king.py`](./verify_lead_isotope_king.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=0513b8e575b7c37f9c46bd3cb803e521eb2cdb92e015a09c6b73568fd7428d1c`
- **Lean 4.36.0 Module:** [`lean/LeadIsotopeKingPlot.lean`](./lean/LeadIsotopeKingPlot.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact Pb King-plot collinearity (slope 1106/907, intercept 6279/907), inverse-mass telescoping (-1/10608), and NMS+SMS cancellation (-264).

- Verified 3 exact-Q suites covering 3x3 King-plot collinearity over Pb isotopes 204/206/207/208, inverse-mass telescoping (-1/10608), and 283.3nm k_MS=-264
- Formalized 20 Init-only Lean 4.36.0 theorems including det3King_collinear_line, kingSlopeCleared_normalized_vanishes, and muDiff_telescope (ALL_ZERO_BAD)
