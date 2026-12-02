# Optimality of FirstFit and CBIP Online Coloring in the Random Order Model (`arXiv:2612.00702`): Complete Constructive Lean 4 Formalization of `lem:witness`, `lem:bip-palette` & Geometric Arrival Identity

- **Original Paper:** Yuechuan Xu, *"The optimality of FirstFit and CBIP online coloring on some graph classes in the random order model"*, [arXiv:2612.00702](https://arxiv.org/abs/2612.00702) (2026).
- **Attribution & Scope:** The random-order online coloring bounds (`thm:tree`, `thm:bipartite`, `thm:upper`), the directed witness lemma (`lem:witness`: $C_{\mathrm{FF}}(G, \pi) \le (d + 1) L$), and the expected palette growth lemma (`lem:bip-palette`) are due to Yuechuan Xu (`arXiv:2612.00702`). Our contribution is a complete constructive, zero-`Classical.choice` Lean 4.36.0 formalization of `lem:witness` (both the arbitrary-length induction AND the constructive finite-list pigeonhole step), `lem:bip-palette`'s two-case bound, and the exact geometric arrival-probability identity of `thm:bipartite`, paired with an exhaustive `2,160`-permutation FirstFit + sharpness witness audit in zero-float Python.

## Verified Results

1. **Complete Constructive Proof of Lemma `lem:witness` (`lem_witness_directed_path` & `firstfit_one_step_pigeonhole`):**
   - Proves constructively for ALL $d \ge 0$ and ALL $r \ge 1$ that any vertex receiving FirstFit color $> (d+1)(r-1)$ ends an increasing directed path on $r$ vertices (`C_FF(G, π) ≤ (d + 1) * L`).
   - Proves the finite-list pigeonhole step (`outs.length < nbrs.length → ∃ w ∈ nbrs, w ∉ outs`) constructively with `0 Classical.choice`.
2. **Expected Palette Growth (`lem:bip-palette` — `lem_bip_palette_two_case_bound`):**
   Proves the exact two-case inequality $|L \cup R| + |R| + \mathbf{1}_{R \subseteq L} \ge |L| + |R| + 1$ driving $\mathbb{E}|P_u| \ge \frac{1}{2}(\mathbb{E}|P_\ell| + \mathbb{E}|P_r|) + \frac{1}{2}\mathbb{P}[T_u < H_u]$.
3. **Exact Geometric Arrival Identity (`thm:bipartite` — `bipartite_geometric_arrival_identity`):**
   Proves $3 \cdot 3^h (3^{h+1} + 1) = 2 \cdot 3^{h+1} (1 + \sum_{j=0}^h 3^j)$ for ALL depths $h \in \mathbb{N}$ (equivalently $\frac{3^h}{1 + \sum_{j=0}^h 3^j} = \frac{2}{3}(1 - \frac{1}{3^{h+1}+1})$).
4. **Exhaustive Executable Audit (`verify_firstfit_directed_witness.py`):**
   - Runs FirstFit + explicit backward-witness extraction across ALL `3 × 720 = 2,160` arrival permutations on 6-vertex $d$-trees ($d = 1, 2, 3$), plus sharpness witnesses attaining $C_{\mathrm{FF}} = (d + 1) L$ for $d = 1..4$, `256` subset pairs for `lem:bip-palette`, and pure-`ℚ` geometric identity checks for $h = 0..25$.

## Reproducibility

- **Python (`0/0/0` AST audit):**
  ```bash
  python -W error src/verify_firstfit_directed_witness.py
  ```
- **Lean 4.36.0 (`4/4` theorems, `0 Classical.choice`, `0 sorry`, `0 warnings`):**
  ```bash
  lean -DwarningAsError=true lean/FirstFitDirectedWitness.lean
  ```
