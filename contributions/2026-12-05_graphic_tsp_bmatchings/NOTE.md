# Cycle #486: arXiv:2611.13585 — Approximating graphic TSP by $b$-matchings

- **Paper:** *Approximating graphic TSP by $b$-matchings* (Swati Gupta, Mehrdad Sohrabi, Levent Tunçel; `arXiv:2611.13585`, `cs.DS / math.CO`).
- **Lean 4.36.0 (`GraphicTspBmatchings.lean`):** 20 constructive theorems (`0 sorry`, `0 warnings`, `0 Classical.choice`, `0 Quot.sound`) formalizing:
  - Exact ratio improvement `89/64 = 7/5 - 3/320`, DFS star removable edge counts `|N| + |S| = n - 1` and `m - \sum (k_S - 1) = n - 1`, and nonroot back-edge sparsity `\sum_{S \ne S_r} t_S \le n - 4` (`Eq. s12pair:sparsity`).
  - Exact per-star loop-projection equivalence `(k_S - 1) + (2 - \min(2, k_S + 1 - (s + c))) = s + \max(c, k_S - 1 - s)` (`Eq. eq:repair-nonloop-cost`) proving \LPtwo{} reduction to $\Phi_{G,\mathcal{S}}(y)$.
  - Exact scaled `Q^{(0)}` excess identity (`4n/3 - 2/3 + 2/3 \sum e_S`), `Q^{(2)}` connector bound `\min(u, 2 - u) \le 1`, dyadic scale-256 verification of `Lemma proc:local-star-bound` (`\max\{Y_{c_S}, t_S - Y(S_H)\} \le 1/4 + (x_{uv} + a_S)/8 + t_S/64`), and global `(89n - 52)/64` and `89/64 \SubtourLP(G) - 17/64(\SubtourLP(G) - n) - 13/16` tour bounds.
  - Exact `4`-regular `4`-connected `\Phi(x^{init}) = 5n/4 - 1/2`, deficient 3-edge Blossom violation `3/4 < 1` & repair, paid-increase bound `(n-2)/5 \implies \le 13n/10 - 3/5`, and strict separation `13n/10 - 3/5 < 4n/3 - 2/3` for all `n \ge 3`.
- **Exact Zero-Float Python Verifier (`verify_graphic_tsp_bmatchings.py`):**
  - Constructed concrete 2-connected and 4-regular 4-connected graphs (subdivided-$K_4$, triangular prism $K_3 \square K_2$, $K_{3,3}$, Octahedron $O_6$, Wagner graph $M_8$, circulants $C_8(1,2), C_9(1,2), C_{10}(1,2)$, plus Paper Fig. `proc:star-split(a)` completion), exhaustively verified the DFS `Star` removable system connectivity property over ALL tuple selections $\prod_{S \in \mathcal{S}} S$, and exhaustively checked EVERY feasible integral `odd(H^\circ)`-join + reconnection multigraph against `Phi_H(J, \gamma)` and `Phi_{G,\mathcal{S}}(J)` (up to `2^16` edge subsets), confirming 100% Eulerian connectivity & exact cost equality.
  - Verified exact `Fraction` Blossom cut feasibility across ALL cuts `(U, F)` with `|C \ F|` odd for `Q^{(0)}`, `Q^{(1)}`, `Q^{(2)}`, and `Y = 3/4 Q^{(1)} + 1/4 Q^{(2)}` on concrete `SubtourLP` extreme instances, plus `4`-regular `4`-connected `x^{init}` cut violations & repaired `\bar x \le 13n/10 - 3/5`.
- **Caught TeX Typo in `arXiv:2611.13585`:**
  - `main.tex:1264`: `Thus the boundary sum therefore remains` (duplicated `"Thus ... therefore"`).
