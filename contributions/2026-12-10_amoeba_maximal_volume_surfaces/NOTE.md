# Real surfaces with amoebas of maximal volume (`arXiv:2612.08825`)

- **Cycle:** `#3189` | **Contrib:** `#25444` | **Sweep:** `#28315`
- **Opportunity ID:** `OPP-2026-12-10-28220`
- **Domain:** `Algebraic Geometry (math.AG)`
- **Python Verifier (`-W error`):** [`verify_amoeba_maximal_volume_surfaces.py`](./verify_amoeba_maximal_volume_surfaces.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=dc1eadfeada905ab053717c5638d2c9c392e42f0f14333d425cebca47b05d100`
- **Lean 4.36.0 Module:** [`AmoebaMaximalVolumeSurfaces.lean`](./AmoebaMaximalVolumeSurfaces.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies logarithmic tangent criticality det(R_z) = 0 L:logtangent, amoeba volume/mass Bezout saturation Vol(A(V))/pi^{2k} <= M(V)/pi^{2k} <= alpha(V) C:finite, and real involution fixed-locus bounds n2:L:mass.

- Verified 3 exact-Q tropical/real algebraic surface suites confirming R_z criticality nullspace, d^{2k} Bezout mass bounds, and fixed-point saturation
- Formalized 20 Init-only Lean 4.36.0 theorems including regular_log_tangent_det_five, critical_log_tangent_nullspace, and amoeba_vol_le_mass_le_alpha (ALL_ZERO_BAD)
