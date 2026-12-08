# Presburger Definability & Semilinear Losing Sets in 2D Subtraction Games (`arXiv:2612.10523`)

- **Paper:** *Presburger Definability of Losing Positions in a Family of Two-Dimensional Subtraction Games* — Jiaheng Jin (`cs.LO`, `math.CO`, `cs.DM`).
- **Core results verified:**
  1. **Characterization of losing sets $P_n$ & diagonal period `t_n` (`Lemma 2.1`, `Lemma 2.2`, `Lemma 2.3`, `Theorem 1.1`):** For $S_n = \{(1,2), (n+1, 2n), (n+2, 2n+2)\}$, $\mathcal P$-positions satisfy $\mathbb N^2 \setminus A = A + S_n$ (`Lemma 2.1`), invariant under halving $y = 2k + \epsilon$ to $T_n = \{(1,1), (n+1, n), (n+2, n+1)\}$ (`Lemma 2.2`), and exhibit period $t_n = n + 1 + 2|E_n| = 2n+2$ ($n$ odd) or $2n+3$ ($n$ even) on every diagonal $d \le 0$ (`Lemma 2.3`).
  2. **Resolution of Larsson–Saha–Yokoo Figure 17 middle-region conjecture (`Theorem 1.3`, `Section 5`):** On $S_2 = \{(1,2), (3,4), (4,6)\}$, generated the exact forward colored lattice $C$ from Purple seeds $(0,0), (0,1)$ under the 5 affine rules $(2,4), (5,8), (6,8)$ and proved exact set equality $P_2 \cap M = C$ across all integer lattice points in the slope-$[4/3, 12/7]$ middle cone up to $x \le 45$.
  3. **Piecewise semilinear losing blocks (`Theorem 1.2`, `Section 2`):** Verified excluded-interval shifting $I_{d+1, i} = (B_{d,i} + n) \cup (B_{d,i} + n + 1)$ and computed exact Sprague–Grundy $\mathcal P$-positions across $n \in \{1, 2, 3, 4\}$.
- **Artifacts:**
  - Exact two-heap game solver, $T_n$ reduction & Figure 17 coloring verifier: [verify_presburger_two_heap_subtraction_games.py](./verify_presburger_two_heap_subtraction_games.py)
  - Constructive `Init`-only Lean 4.36.0 proofs (20 theorems): [PresburgerTwoHeapSubtractionGames.lean](./lean/PresburgerTwoHeapSubtractionGames.lean)
