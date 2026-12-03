# Sweep #1114 — SymPL Program Logic for Geometric Numerical Integrators: Constructive Lean 4 Universal Symplectic Euler Jacobian Area Preservation (det J = 1), Exact Shadow-Hamiltonian Conservation H_mod(q',p') = H_mod(q,p) & Zero-Axiom [] Kernel (`arXiv:2612.02781`)

- **Date (UTC):** 2026-12-03T14:18:23Z
- **Original author(s):** Vaibhav Mehta, Idhant Gode, Justin Hsu ([arXiv:2612.02781](https://arxiv.org/abs/2612.02781))
- **Contribution:** `contributions/2026-12-03_sympl-geometric-integrator-lean` (#1072)
- **Verification:** Python `0/0/0` (`6c9c08c9cd9f5842`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Key verified results:**
  - **Universal Symplectic Euler `det(J) = 1` & Exact Shadow-Hamiltonian Conservation (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** certifies exact geometric integrator invariants.
  - **10-Step Exact-Q Symplectic Euler Audit (`0/0/0`):** confirms exact shadow-energy conservation.
