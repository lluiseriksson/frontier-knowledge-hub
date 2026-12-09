# Gravitational transverse-momentum distributions and mechanical properties of pseudoscalar mesons (`arXiv:2612.10459`)

- **Cycle:** `#2566` | **Contrib:** `#21456` | **Sweep:** `#23687`
- **Opportunity ID:** `OPP-2026-12-09-23592`
- **Domain:** `Hadron Structure, Gravitational TMDs & Light-Front Sudakov Algebra (hep-ph)`
- **Python Verifier (`-W error`):** [`verify_meson_gravitational_tmd.py`](./verify_meson_gravitational_tmd.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=4c8ea8ff2f531ea6427c90ffae52370099b92e3c2ce3adbf512b9b10875253eb`
- **Lean 4.36.0 Module:** [`lean/MesonGravitationalTmd.lean`](./lean/MesonGravitationalTmd.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies light-front Sudakov metric relations P^2=M^2, N^2=0, P.N=1, twist-2/3 TMD projections, and symmetric/antisymmetric EMT form splitting.

- Verified 3 exact-Q Sudakov basis orthogonality, twist projection trace, and EMT symmetric/antisymmetric decomposition checks
- Formalized 20 Init-only Lean 4.36.0 theorems including emt_sym_anti_reconstruct, emt_sym_anti_cancel, and lightcone_dot_comm (ALL_ZERO_BAD)
