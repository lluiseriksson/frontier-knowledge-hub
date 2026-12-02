# Tile Complexity of Probabilistic Line Assembly (`arXiv:2612.01022`): Constructive Lean 4 Proof of Exact Positive-Ternary Markov Recurrence & Strict $m < 3\log_3 N + 1$ Bound

- **Original Paper:** Divya Bajaj, Bin Fu & Robert Schweller (University of Texas Rio Grande Valley), *How Many Tiles Does It Take to Build a Line in Expectation and with Confidence?*, [arXiv:2612.01022](https://arxiv.org/abs/2612.01022) (Dec 2026).
- **Hub Attribution & License:** The one-pad bijective base-3 construction (`thm:one-upper`), matching lower bound (`thm:one-lower`), two-pad/flexible-glue constructions, and concentration theorems are explicitly credited to Bajaj, Fu & Schweller. Independent zero-dependency Lean 4.36.0 formalization (sharpening Theorem 1's `<=` to strict `3^{m-1} < N^3` for all $N \ge 2$ without external axioms) and exact rational Bellman verification over $N \in [1, 2000]$ are contributed by Lluis Eriksson (`editor@airr.science`, MIT for code/Lean, CC-BY-4.0 for notes).

## 1. Verified Results & Strict Sharpening

1. **Exact Positive-Ternary Markov Recurrence (`Theorem 1` / `thm:one-upper`):**
   - Formalized constructively in Lean 4 that the cleared Bellman equation at $g_{i-1}$ with $(3 - d)$ resets to $B$ and $(d - 1)$ resets to $A$ (`3*E_i + (3 - d) = 3*E_{i-1} + 3 + 2*E_i`) is equivalent to Horner's step $E_i = 3 E_{i-1} + d$ for all $d \in \{1, 2, 3\}$.
   - Verified every individual state's exact rational Bellman equation $H[s] = 1 + \frac{1}{\deg}\sum H[\text{next}]$ over $\mathbb{Q}$ for $N \le 100$ and exact $\mathbb{E}[L] = N$ for all $N \in [1, 2000]$ (including Section 3.1.2's worked example $N = 100$, $99 = (3, 1, 2, 3)_3^+$, $m = 13$).
2. **Universal Strict Bound $3^{m - 1} < N^3$ (i.e., $m < 3\log_3 N + 1$ Strictly for All $N \ge 2$):**
   - Proved universally in zero-`Classical.choice` Lean 4 from $2N \ge (2a_1 + 1) \cdot 3^{k-1} + 1$ and the three exact cubic gaps $8 \cdot 3^1 = 24 < 27 = 3^3$, $8 \cdot 3^2 = 72 < 125 = 5^3$, and $8 \cdot 3^3 = 216 < 343 = 7^3$.

## 2. Independent Verification Artifacts

- **Zero-float Python verifier:** `src/verify_tile_line_complexity.py` — `python -W error`, `AST_AUDIT: 0/0/0`, `SHA256-16: f7a1663f7188f5b1`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 formalization:** `lean/TileLineComplexity.lean` — `lean -DwarningAsError=true`, `4/4` theorems (`0 sorry`, `0 warnings`, `0 Classical.choice`, `1` axiom-free), `1.44s`.
