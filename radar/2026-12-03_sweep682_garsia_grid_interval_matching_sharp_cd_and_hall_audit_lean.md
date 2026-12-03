# Sweep #682 — Sharp Constant c_d = d^{d/2} for Garsia's Interval Matching Problem on Grids: Constructive Lean 4 Opposite-Corner Scaling, All-(d, n) Gap & Zero-Axiom [] Containment Preorder (`arXiv:2612.03334`)

- **Date (UTC):** 2026-12-03T05:43:57Z
- **Original author(s):** Yu Pan & Tianyu Yuan ([arXiv:2612.03334](https://arxiv.org/abs/2612.03334))
- **Contribution:** `contributions/2026-12-03_garsia-grid-interval-matching-sharp-cd-and-hall-audit-lean` (#664)
- **Verification:** Python `0/0/0` (`eb1a1a791ec1d428`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Key verified results:**
  - **Opposite-Corner `c_d^2 = d^d` Scaling, All-`(d, n)` Gap & Zero-Axiom `[]` Preorder Rigidity (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves `(d(n-1)^2)^d = d^d((n-1)^d)^2`, strict `(n-1)^d < n^d - 1` (`d >= 2`), and zero-axiom maximal-interval rigidity.
  - **33-Instance Exact Kuhn Bipartite Matching & `d = 1..8` Sharpness Audit (`0/0/0`):** certifies Hall injections on `[3]^2, [4]^2, [2]^3` and explicit failure witnesses for `c^2 = (99/100) d^d`.
