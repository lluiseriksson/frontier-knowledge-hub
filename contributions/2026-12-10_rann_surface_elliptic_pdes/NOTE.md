# Quantitative Error Analysis of Randomized Neural Networks for Elliptic Surface PDEs (`arXiv:2612.08682`)

- **Cycle:** `#3238` | **Contrib:** `#25493` | **Sweep:** `#28364`
- **Opportunity ID:** `OPP-2026-12-10-28269`
- **Domain:** `Numerical Analysis (math.NA)`
- **Python Verifier (`-W error`):** [`verify_rann_surface_elliptic_pdes.py`](./verify_rann_surface_elliptic_pdes.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=bd7f24380f1d99a90cbfcb30c20a24b8f7e81692c638c150028e3a349bf23421`
- **Lean 4.36.0 Module:** [`RannSurfaceEllipticPdes.lean`](./RannSurfaceEllipticPdes.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Sobolev-to-Barron threshold s > 4 + d/2 satisfied at H^6 for d in {2, 3} prop:sobolev-to-barron, normalized conormal vector metric pairing eq:conormal-coordinate, and zero-mean L2 residual estimate cor:atlas-residual-L2.

- Verified 3 exact-Q surface-PDE suites confirming H^6 > H^{4+d/2} embedding margin, conormal unit orthogonality, and zero-mean patch stability bound 1/2 <= 3/4
- Formalized 20 Init-only Lean 4.36.0 theorems including sobolev_barron_threshold_cleared, h6_suffices_surface_dim_three, and derivative_envelope_bound (ALL_ZERO_BAD)
