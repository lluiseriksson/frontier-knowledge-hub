# From Rest to Rotation: Antisymmetric Attention Creates Rotating Steady States in Mean-Field Transformer Dynamics (`arXiv:2612.10548`)

- **Cycle:** `#2543` | **Contrib:** `#21433` | **Sweep:** `#23664`
- **Opportunity ID:** `OPP-2026-12-09-23569`
- **Domain:** `Mean-Field Transformer Dynamics & Antisymmetric Attention (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_antisymmetric_attention_rot.py`](./verify_antisymmetric_attention_rot.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=6965e8890a05a1289c4d4bd5bb1810c7235335e48b43263011b83cd9d8731a52`
- **Lean 4.36.0 Module:** [`lean/AntisymmetricAttentionRot.lean`](./lean/AntisymmetricAttentionRot.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies skew-orthogonal vanishing x.(Ax)=0, even energy symmetry under eps -> -eps, symmetric projection D+D^T=2D_s, and nonpositive dissipation.

- Verified 3 exact-Q skew-rotation orthogonality, energy evenness under eps -> -eps, and nonpositive Gibbs dissipation checks
- Formalized 20 Init-only Lean 4.36.0 theorems including skew_quad_vanishes, skew_bilinear_antisymm, and energy_even_in_eps (ALL_ZERO_BAD)
