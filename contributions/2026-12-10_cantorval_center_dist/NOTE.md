# Center of Distances of Geometric Cantorvals (`arXiv:2612.09143`)

- **Cycle:** `#3059` | **Contrib:** `#24574` | **Sweep:** `#27295`
- **Opportunity ID:** `OPP-2026-12-10-27200`
- **Domain:** `Metric Geometry (math.MG)`
- **Python Verifier (`-W error`):** [`verify_cantorval_center_dist.py`](./verify_cantorval_center_dist.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=6fcbce93c06049b0dd04aaca43d270d74d03d4543b4f08b27204e776b8d69059`
- **Lean 4.36.0 Module:** [`CantorvalCenterDist.lean`](./CantorvalCenterDist.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies self-similar Cantorval gap bounds eq:ss/eq:copies, forbidden center interval (L_t, U_t) at q=1/3 eq:LU, overlap chain eq:chain, and F_3/F_5 interval containment.

- Verified 3 exact-Q suites confirming (q^2, q-q^2) gaps for q in [1/3, 0.474], forbidden interval (5/18, 7/18) at q=1/3, and F_3/F_5 endpoint widths
- Formalized 20 Init-only Lean 4.36.0 theorems including subinterval_gap_nonempty, f3_width_identity, and cantorval_overlap_chain_head (ALL_ZERO_BAD)
