# SymPL Program Logic for Geometric Numerical Integrators: Constructive Lean 4 Universal Symplectic Euler Jacobian Area Preservation (det J = 1), Exact Shadow-Hamiltonian Conservation H_mod(q',p') = H_mod(q,p) & Zero-Axiom [] Kernel

- **Original Paper:** Vaibhav Mehta, Idhant Gode, Justin Hsu, [arXiv:2612.02781](https://arxiv.org/abs/2612.02781)
- **Date (UTC):** 2026-12-03T14:18:23Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6c9c08c9cd9f5842`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_sympl_geometric_integrator.py`](src/verify_sympl_geometric_integrator.py), [`lean/SymplGeometricIntegrator.lean`](lean/SymplGeometricIntegrator.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Vaibhav Mehta, Idhant Gode, and Justin Hsu ([arXiv:2612.02781](https://arxiv.org/abs/2612.02781), *A SymPL Program Logic for Geometric Numerical Integrators*) present SymPL, a Hoare-style program logic whose assertions are differential forms for mechanically verifying geometric invariants of numerical integrators.

## Our Verified Contribution

1. **Universal Symplectic Euler Jacobian Preservation (`det([[1 - h^2*k, h], [-h*k, 1]]) = 1`), Universal Exact Shadow-Hamiltonian Conservation (`H_mod(q + h*p', p') = H_mod(q, p)` for `H_mod = p^2 + k*q^2 - h*k*q*p`, ALL `h, k, q, p : Int`) & Zero-Axiom `[]` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact symplectic 2-form invariance and exact modified-energy conservation.
2. **10-Step Exact-Q Symplectic Euler Shadow-Hamiltonian & `det(J) = 1` Audit (Python `0/0/0`):** verifies exact rational invariance across 10 integration steps.
