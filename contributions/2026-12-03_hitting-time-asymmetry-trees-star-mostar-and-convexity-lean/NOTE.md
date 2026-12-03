# Hitting Time Asymmetry Index of Graphs A(T) = TTI(T) >= Mo(T): Constructive Lean 4 All-n Star Equality, Universal Tree Transmission Convexity & Zero-Axiom [] P_4 Separation

- **Original Paper:** Shunya Tamura, Jose Luis Palacios & Aleksandar Petojevic, [arXiv:2612.03860](https://arxiv.org/abs/2612.03860)
- **Date (UTC):** 2026-12-03T05:43:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0f01592f879b6967`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_hitting_time_asymmetry_trees.py`](src/verify_hitting_time_asymmetry_trees.py), [`lean/HittingTimeAsymmetryTrees.lean`](lean/HittingTimeAsymmetryTrees.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Shunya Tamura, Jose Luis Palacios, and Aleksandar Petojevic ([arXiv:2612.03860](https://arxiv.org/abs/2612.03860), *The Hitting Time Asymmetry Index of Graphs*) show via tree hitting-time identities of Georgakopoulos and Wagner that the hitting-time asymmetry index satisfies `A(T) = TTI(T)` (total transmission irregularity) on every tree `T`, establish `A(T) >= Mo(T)` (Mostar index) with equality precisely for stars, and bound `A(T)` via Wiener and hyper-Wiener indices.

## Our Verified Contribution

1. **All-`n` Star Exact Equality `A(K_{1, n-1}) = Mo(K_{1, n-1}) = (n - 1)(n - 2)`, Universal Path Convexity of `W` & Zero-Axiom `[]` `P_4` Separation (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) exact star equality `TTI(K_{1, n-1}) = Mo(K_{1, n-1}) = (n - 1)*(n - 2)` for ALL `n >= 2`; (b) universal strict convexity of tree vertex transmission along ANY 2-edge path `u - v - w`: `W(u) - 2*W(v) + W(w) = 2 * n_v >= 2 > 0` (the structural mechanism forcing strict `A(T) > Mo(T)` for every non-star tree!); and (c) **ZERO-AXIOM `[]`** exact verification on `P_4`: `A(P_4) = TTI(P_4) = 8 > 4 = Mo(P_4)`.
2. **18-Tree Exact Markov-Chain Gaussian Elimination Hitting-Time Audit (`n = 2..8`) (Python `0/0/0`):** Solves exact rational random-walk hitting times `H(u, v)` directly on 18 trees (7 stars + 11 non-star trees: paths, double stars, spiders, caterpillars, binary trees), certifying `H(u, v) - H(v, u) == 2*(W(v) - W(u))` pointwise on EVERY pair, `A(T) == TTI(T)` on all 18 trees, `A == Mo` on all 7 stars, and `A > Mo` on all 11 non-stars.
