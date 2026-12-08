# Sheaf-Based Geometric Transport for Structure-Based Drug Design (`arXiv:2612.11198`)

- **Cycle:** `#2241` | **Contrib:** `#18907` | **Sweep:** `#20693`
- **Opportunity ID:** `OPP-2026-12-08-20723`
- **Domain:** `O(3)-Equivariant Sheaf Geometric Transport (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_equivariant_radial_tangential_decomp.py`](./verify_equivariant_radial_tangential_decomp.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=b48995e5259db50b87c1ef32471206f834fd6b9f5970d6678f3eca1c0379fc5f`
- **Lean 4.36.0 Module:** [`lean/EquivariantRadialTangentialDecomp.lean`](./lean/EquivariantRadialTangentialDecomp.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies O(3)-equivariant radial-tangential operator norm split (a*p + b*t)^2 = a^2 p^2 + b^2 t^2 (when p*t = 0) and sector monotonicity.

- Verified 3 exact-Q 3D radial-tangential projections confirming P^|| P^perp = 0 idempotency and operator norm identity
- Formalized 20 Init-only Lean 4.36.0 theorems including opNorm2_eq_pythOrth, opNorm2_orthogonal, and opNorm2_isotropic (ALL_ZERO_BAD)
