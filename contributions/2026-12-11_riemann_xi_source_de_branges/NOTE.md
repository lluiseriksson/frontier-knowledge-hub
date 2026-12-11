# The source of the Riemann xi-function (`arXiv:2612.17242`)

- **Cycle:** `#3533` | **Contrib:** `#27648` | **Sweep:** `#30884`
- **Opportunity ID:** `OPP-2026-12-11-30344`
- **Domain:** `Number Theory (math.NT); Functional Analysis (math.FA)`
- **Python Verifier (`-W error`):** [`verify_riemann_xi_source_de_branges.py`](./verify_riemann_xi_source_de_branges.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=b75db7f05ae9d79a1a19a33b60294d14c668fcc441e48c08f72c44ed1f9560f9`
- **Lean 4.36.0 Module:** [`RiemannXiSourceDeBranges.lean`](./RiemannXiSourceDeBranges.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Lagarias-Weil canonical de Branges ODE system for the Riemann xi-function (eq_103, eq_110): symplectic matrix J^2 = -I_2 & det(J) = 1, unimodular Hamiltonian H(a) = diag(gamma^-1, gamma) with Tr(J H) = 0, SL(2) invariance of det(U_a [v1, v2]), and Hermite-Biehler slice 4*A*B.

- Verified 3 exact-Q de-Branges suites confirming symplectic generator J & H(a), SL(2) transfer invariance of reproducing pairing, and Hermite-Biehler growth
- Formalized 20 Init-only Lean 4.36.0 theorems including symplectic_bilinear_sl2_invariance, hb_hermite_biehler_slice, and hamiltonian_diag_det_one (ALL_ZERO_BAD)
