# Sweep #4221 — A fifth-order conservative Hermite WENO remapping method based on pseudo-time PDEs on deforming meshes: Constructive Lean 4 Universal discrete flux-telescoping conservation proving three-cell conservative remapping with zero boundary fluxes and arbitrary interior numerical fluxes `f1, f2` preserves exact total integral mass (`(u1 - f1) + (u2 - (f2 - f1)) + (u3 + f2) = u1 + u2 + u3`) (`arXiv:2612.01124`)

- **Date (UTC):** 2026-12-04T09:45:40Z
- **Original author(s):** Kexin Zhang, Min Zhang, Jianxian Qiu ([arXiv:2612.01124](https://arxiv.org/abs/2612.01124))
- **Contribution:** `contributions/2026-12-04_hweno5-mesh-cons-lean` (#4121)
- **Verification:** Python `0/0/0` (`e5286654a670c93f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal discrete flux-telescoping conservation proving three-cell conservative remapping with zero boundary fluxes and arbitrary interior numerical fluxes `f1, f2` preserves exact total integral mass (`(u1 - f1) + (u2 - (f2 - f1)) + (u3 + f2) = u1 + u2 + u3`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Conservative Hermite-WENO Deforming-Mesh Discrete-Mass Conservation) (`0/0/0`):** exact arithmetic audit (`e5286654a670c93f`).
