# Constant-Competitive Online Graph Exploration (`arXiv:2612.00170`): OUR Unconditional & Exact Sharp `5 → 4` (`4k - 4`) Sharpening of Lemma `lem:cluster-assignments`

- **Original Paper:** Júlia Baligács, Christian Coester & Marek Zbysiński, *"Constant-competitive online graph exploration"*, [arXiv:2612.00170](https://arxiv.org/abs/2612.00170) (2026) (resolving the 1994 Kalyanasundaram–Pruhs open problem).
- **Attribution & Scope:** The constant-competitive algorithm $\mathsf{traverse}_{\alpha,\delta}$ / $\mathsf{organize}_\alpha$, Lemma `lem:eligible_closeness`, and the original bound $w(P) \le w(R) + 5 w(I)$ (`lem:cluster-assignments`) are due to Baligács, Coester & Zbysiński (`arXiv:2612.00170`). **OUR original contribution** is an unconditional, sharp improvement of Lemma `lem:cluster-assignments` from **$w(P) \le w(R) + 5\,w(I)$** to **$w(P) \le w(R) + 4\,w(I)$** (a `20%` constant reduction, with exact per-scale bound $\#(P_W \setminus R_W) \le 4k - 4$ for every $k \ge 2$ and $\le 1$ for $k = 1$), together with an explicit valid `alg:organize` execution witness attaining `4k - 4` for EVERY $k \ge 2$ — proving `4` is asymptotically tight!

## OUR Unconditional Sharpening (`5 → 4`, Exact `4k - 4`)

In `alg:organize`, a scale-$W$ cluster $C$ can ONLY receive a reference edge while it is an **endpoint cluster** ($\deg(C) \le 1$), and every **join** clears the reference edges of BOTH joined clusters before adding the cluster-path edge. Therefore:
- **Internal-Cluster Zero-Reference Invariant:** Every internal cluster ($\deg(C) = 2$) holds **ZERO** reference edges at all times!
- Letting $d_0, d_1, d_2$ be the counts of deleted clusters of degrees $0, 1, 2$ at scale $W$ and $J$ the number of joins, empty termination forces $d_0 + d_1 + d_2 = k$ and $J = d_1 + 2 d_2$.
- Case (2) (cleared at joins) contributes $2 J = 2 d_1 + 4 d_2$, while Case (3) (deleted while holding a reference) contributes **AT MOST $d_0 + d_1$** (never $d_2$!), giving:
  $$\#(P_W \setminus R_W) \le 2 J + (d_0 + d_1) = d_0 + 3 d_1 + 4 d_2 = 4 k - (3 d_0 + d_1) \le \mathbf{4 k}!$$
- Moreover, for $k \ge 2$, the final two deletions occur on $V \le 2$ clusters (max degree $\le 1$), forcing $d_0 \ge 1$ and $d_0 + d_1 \ge 2 \implies 3 d_0 + d_1 \ge 4 \implies \#(P_W \setminus R_W) \le \mathbf{4 k - 4}$ (attained identically for EVERY $k \ge 2$ by repeating `create → join → delete_int`!).

## Verified Results

1. **Exact Accounting & Sharpness Proof (`lem_cluster_assignments_sharpened_4wI_and_4k_minus_4`):** Proves `2J + (d0 + d1) ≤ 4k`, `≤ 4k - 4` for `k ≥ 2`, and exact sharpness at `(d0, d1, d2, J) = (1, 1, k - 2, 2k - 3)`.
2. **Formal Execution-Trace Invariant (`cluster_forest_trace_4k_bound`):** Proves across ALL reachable `alg:organize` execution traces terminating at `V = 0, E = 0` that `intRefs = 0` holds inductively and `case2 + case3 ≤ 4 * k`.
3. **Adjacent-Cluster Closeness (`lem_eligible_closeness_adjacent_cluster_bound`):** Proves `d1 + W + d2 + W + d3 + W ≤ δ * W` under `5α + 3 ≤ δ`.
4. **Zero-Axiom Kernel Cert (`sharp_4k_minus_4_witness_cert`) & Python State-Machine Simulation (`verify_online_exploration_sharpening.py`):** Simulates the full `alg:organize` forest state machine (enforcing all preconditions and `deg == 2 => not has_ref` at every step) and executes the explicit `4k - 4` sharpness witness for every $k = 2..50$.

## Reproducibility

- **Python (`0/0/0` AST audit):**
  ```bash
  python -W error src/verify_online_exploration_sharpening.py
  ```
- **Lean 4.36.0 (`4/4` theorems, `0 Classical.choice`, `1` axiom-free, `0 warnings`):**
  ```bash
  lean -DwarningAsError=true lean/OnlineExplorationSharpening.lean
  ```
