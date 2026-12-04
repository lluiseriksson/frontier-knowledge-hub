# Sweep #5506 — Smtlink 3: Rewrite-driven Compilation to SMT-LIB: Constructive Lean 4 Universal Rewrite-Simplification Contraction proving two sequential simplifying rewrites `c2 < c1 < c0` strictly compress SMT-LIB proof obligations `c2 < c0` with exact telescoping clause elimination `(c0 - c1) + (c1 - c2) = c0 - c2` (`arXiv:2612.05749`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Christopher K. Chen (The University of British Columbia), Mark R. Greenstreet (The University of British Columbia), Margo I. Seltzer (The University of British Columbia) ([arXiv:2612.05749](https://arxiv.org/abs/2612.05749))
- **Contribution:** `contributions/2026-12-04_smtlink3-acl2-lean` (#5342)
- **Verification:** Python `0/0/0` (`b71bea0137db9cb3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Rewrite-Simplification Contraction proving two sequential simplifying rewrites `c2 < c1 < c0` strictly compress SMT-LIB proof obligations `c2 < c0` with exact telescoping clause elimination `(c0 - c1) + (c1 - c2) = c0 - c2` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Smtlink 3 Rewrite-Driven SMT-LIB Compilation Clause Reduction) (`0/0/0`):** exact arithmetic audit (`b71bea0137db9cb3`).
