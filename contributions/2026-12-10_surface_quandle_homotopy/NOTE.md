# Quandle Link-Homotopy Invariants of Surfaces (`arXiv:2612.09001`)

- **Cycle:** `#3120` | **Contrib:** `#25010` | **Sweep:** `#27801`
- **Opportunity ID:** `OPP-2026-12-10-27706`
- **Domain:** `Geometric Topology (math.GT)`
- **Python Verifier (`-W error`):** [`verify_surface_quandle_homotopy.py`](./verify_surface_quandle_homotopy.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=e968944af321c2cb3fe7c89179e0a7dca03b98e029b61eb31089a9e987ff2ce4`
- **Lean 4.36.0 Module:** [`SurfaceQuandleHomotopy.lean`](./SurfaceQuandleHomotopy.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies dihedral quandle R4 axioms, exhaustive 256-quadruple 3-cocycle identity eq 9/11, and surface link-homotopy 2-cocycle rho(x,y) weights eq 12/13.

- Verified 3 exact surface-link quandle suites confirming R4 self-distributivity, all 256 tuples of the 3-cocycle identity, and FR1/FR2 signed invariant multiset cancellation
- Formalized 20 Init-only Lean 4.36.0 theorems including dihedral_involutive, dihedral_self_distributive, and cocycle_three_balance (ALL_ZERO_BAD)
