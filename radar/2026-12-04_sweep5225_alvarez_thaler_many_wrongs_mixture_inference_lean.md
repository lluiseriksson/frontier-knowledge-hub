# Sweep #5225 — Many Wrongs Make a Right: Leveraging Biased Simulations Toward Unbiased Parameter Inference (doi:10.1103/lts9-9799 / arXiv:2604.02219): Constructive Lean 4.36.0 Convex-Mixture Bracket Theorem & Kernel (`doi:10.1103/lts9-9799`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Ezequiel Alvarez, Sean Benevedes, Manuel Szewc, Jesse Thaler ([doi:10.1103/lts9-9799](https://doi.org/10.1103/lts9-9799))
- **Contribution:** `contributions/2026-12-04_alvarez-thaler-many-wrongs-mixture-inference-lean` (#5061)
- **Verification:** Python `0/0/0` (`ece1a11793cfdbf1`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Key verified results:**
  - **Universal Convex-Mixture Bracket Theorem (Lean 4 `2/2`, `1` axiom-free `[]`, `0 Classical.choice`):** proves `denom*b <= alpha*s + (denom-alpha)*b <= denom*s` for arbitrary mixture fractions.
  - **Exact Rational Mixture-Simplex Audit (`0/0/0`):** checks `4405/100 = 881/20` (`ece1a11793cfdbf1`).
