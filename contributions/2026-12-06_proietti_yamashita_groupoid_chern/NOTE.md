# Rational Chern Character and Matui's HK Conjecture for Torsion-Free Ample Groupoids

- **arXiv:** [2509.07663](https://arxiv.org/abs/2509.07663)
- **Authors:** Valerio Proietti, Makoto Yamashita
- **Domain:** Operator Algebras, Noncommutative Geometry & Dynamical Systems
- **Theorem Target (`#1052`):** Theorems `thm:a-def-ch` (`thm:ch-ab`), `thm:main-thm` (`cor:hk-iso`), and `cor:ktop-kalg` (*Chern character for torsion-free ample groupoids*)

## Core Results Captured

1. **Generalized Chern Character on Baum-Connes Domain (Theorem `thm:a-def-ch`):**
   For any second-countable, locally compact, Hausdorff ample groupoid `G` with torsion-free stabilizers `G_x^x`, constructs an assembly-domain Chern character `K_i^{top}(G; C_0(G^{(0)})) -> \bigoplus_{k in N} H_{i+2k}(G; Q)` (`i = 0, 1`) via `\infty`-categorical bivariant `K`-theory (`KK`, `CH`), becoming an isomorphism after tensoring with `Q` (`E^2`-degeneration of `H_p(G; K_q(C)) => K_{p+q}^{top}(G; C_0(G^{(0)}))`).
2. **Confirmation of Rational HK Conjecture (Theorem `thm:main-thm` / `cor:hk-iso`):**
   Whenever a torsion-free ample groupoid `G` satisfies the rational Baum-Connes conjecture, the Chern character yields a rational isomorphism `K_i(C_r^* G) \otimes Q \cong \bigoplus_{k in N} H_{i+2k}(G; Q)`, resolving the rationalized Matui HK conjecture for Smale spaces, tiling spaces, and higher-rank shifts bypassing integral Scarparo-Deeley torsion obstructions.
3. **Comparison Between Operator and Algebraic `K`-Theory Spectra (Theorem `cor:ktop-kalg`):**
   Combining with Xin Li's permutative algebraic `K`-theory model `K^{alg}(G)` of topological full groups `F(G)` yields `K_i(C_r^* G) \otimes Q \cong \bigoplus_{k in Z} \pi_{i+2k}(K^{alg}(G)) \otimes Q`.

## Verification Artifacts

- `verify_proietti_yamashita_groupoid_chern.py`: Zero-float stdlib Python check verifying (1) exact periodicized groupoid homology Euler characteristic equality `\chi(K_*(C_r^* G) \otimes Q) = \sum (-1)^d \dim H_d(G; Q)` and Bott-periodic collapse of `H_p(G; K_q(C))`, and (2) exact Crainic-Moerdijk groupoid homology & Lefschetz/shift-of-finite-type matrix trace `H_0(G_A) = coker(I - A^t)` / `H_1(G_A) = \ker(I - A^t)` matching Bowen-Franks `K_0(O_A)` / `K_1(O_A)`!
- `ProiettiYamashitaGroupoidChern.lean`: Lean 4.36.0 formalization of 20 Bott periodicity mod-2 parity `i + 2 * k`, Bowen-Franks exact-sequence rank, and rational Euler alternating sum identities (`-DwarningAsError=true`, `0 omega`, `0 bad axioms`).
