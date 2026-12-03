# Sweep #693 — Hitting Time Asymmetry Index of Graphs A(T) = TTI(T) >= Mo(T): Constructive Lean 4 All-n Star Equality, Universal Tree Transmission Convexity & Zero-Axiom [] P_4 Separation (`arXiv:2612.03860`)

- **Date (UTC):** 2026-12-03T05:43:58Z
- **Original author(s):** Shunya Tamura, Jose Luis Palacios & Aleksandar Petojevic ([arXiv:2612.03860](https://arxiv.org/abs/2612.03860))
- **Contribution:** `contributions/2026-12-03_hitting-time-asymmetry-trees-star-mostar-and-convexity-lean` (#675)
- **Verification:** Python `0/0/0` (`0f01592f879b6967`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Key verified results:**
  - **All-`n` Star Equality `A = Mo = (n-1)(n-2)`, Universal Tree Transmission Convexity & Zero-Axiom `[]` `P_4` Separation (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves star equality, `W(u) - 2W(v) + W(w) = 2n_v >= 2`, and `A(P_4) = 8 > 4 = Mo(P_4)`.
  - **18-Tree Exact Markov-Chain Hitting-Time Gaussian Elimination Audit (`0/0/0`):** verifies `H(u,v) - H(v,u) == 2*(W(v) - W(u))` pointwise and `A(T) == TTI(T) >= Mo(T)` across 18 trees.
