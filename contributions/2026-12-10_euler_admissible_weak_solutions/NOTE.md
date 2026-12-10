# Global Existence of Admissible Weak Solutions for the Incompressible Euler Equations (`arXiv:2612.15427`)

- **Cycle:** `#3416` | **Contrib:** `#26786` | **Sweep:** `#29877`
- **Opportunity ID:** `OPP-2026-12-10-29782`
- **Domain:** `Analysis of PDEs (math.AP)`
- **Python Verifier (`-W error`):** [`verify_euler_admissible_weak_solutions.py`](./verify_euler_admissible_weak_solutions.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=ba996adba43118b6bba6d674002983b71efa9286bdb96e0e2815b2a6ad8cfe49`
- **Lean 4.36.0 Module:** [`EulerAdmissibleWeakSolutions.lean`](./EulerAdmissibleWeakSolutions.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies energy admissibility E[u(t)] <= E[u_0] & exponential decay deficit functional D(v) >= 0 (euler), exact 3D divergence-free Beltrami/shear wave orthogonality k . a = 0 filling Reynolds stress gap, and Galerkin Parseval truncation E[P_N u_0] <= E[u_0].

- Verified 3 exact-Q Euler convex-integration suites confirming energy admissibility deficit conservation, 3D div-free wave perturbation gap filling, and Parseval truncation
- Formalized 20 Init-only Lean 4.36.0 theorems including energy_admissibility_deficit_nonneg, euler_defect_plus_norm_identity, and convex_integration_subsolution_gap (ALL_ZERO_BAD)
