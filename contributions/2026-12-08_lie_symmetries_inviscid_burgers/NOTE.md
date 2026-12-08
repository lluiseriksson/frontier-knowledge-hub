# Comment on A Note on Lie Symmetries of Inviscid Burgers Equation (`arXiv:2612.11100`)

- **Cycle:** `#1907` | **Contrib:** `#18418` | **Sweep:** `#19914`
- **Opportunity ID:** `OPP-2026-12-08-19944`
- **Domain:** `Differential Geometry & Lie Symmetries (math.DG)`
- **Python Verifier (`-W error`):** [`verify_lie_symmetries_inviscid_burgers.py`](./verify_lie_symmetries_inviscid_burgers.py) — `CHECKS=87`, `OVERALL: ALL PASS`, `CERT_SHA256=281ce9fcdb39f698bb3921a11bc851e5a427b963d4fad484066de70d383a37a9`
- **Lean 4.36.0 Module:** [`lean/LieSymmetriesInviscidBurgers.lean`](./lean/LieSymmetriesInviscidBurgers.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Exhibits explicit 8-dimensional Lie algebra anti-isomorphism rho: g -> sl(3,R), removes redundant generator X = v_4 - v_5, and classifies all zeroth-order conservation laws and optimal 1D subalgebras.

- Verified exact Q tracelessness across all 8 sl(3,R) basis matrices, Jacobi bracket closure, nilpotency of v_4 - v_5, and Burgers divergence cancellation D_t Phi(u) + D_x Psi(u) = 0
- Formalized 20 Init-only Lean 4.36.0 theorems for sl(3,R) representation trace (2*c2-c6)+(2*c6-c2)-(c2+c6) = 0, flux divergence zeroing, and Cartan+root splitting (ALL_ZERO_BAD)
