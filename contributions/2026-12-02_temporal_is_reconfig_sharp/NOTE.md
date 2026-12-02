# Sweep #207 / Contrib #187 (OPP-2026-12-02-231): Exact Depth-1 Dichotomy, Distributive-Lattice Polynomial Algorithm for Temporal Cycles ($\Delta \le 2$), Sharp Depth-2 Reduction Tightening & Snapshot-Reordering Separation for `TISR` (`arXiv:2611.41081`)

- **Target paper:** Duncan Adamson, *"$k$'s a crowd: Reconfiguring independent sets in temporal graphs"* (`arXiv:2611.41081`, Information Processing Letters).
- **Verifier:** `contributions/2026-12-02_temporal_is_reconfig_sharp/src/verify_temporal_is_reconfig_sharp.py` (`python -W error`, zero-float exact $\mathbb{Z}/\mathbb{Q}$, `OVERALL: ALL PASS`).
- **Certificate:** `contributions/2026-12-02_temporal_is_reconfig_sharp/certificates/temporal_is_reconfig_sharp_cert.json` (SHA-256 `3286f9e771f9e0f2d2ea16dd55c34365ed75589d5a2a61c3696e15765d111f80`).
- **Lean 4.36.0 Formalization:** `contributions/2026-12-02_temporal_is_reconfig_sharp/lean/TemporalISReconfigSharp.lean` (`14/14` theorems, `0 sorry`, `0 warnings`, **`0 Classical.choice`**).

## Summary of Unconditional Breakthroughs

1. **Theorem 1 (Exact Depth-1 Temporal Star Formula & Complete Tree-Depth Dichotomy):**
   - Adamson proves `TISR` is NP-complete on trees of depth $2$, leaving depth $1$ (temporal stars $K_{1,m}$) unaddressed.
   - We prove the exact closed form for every temporal star $\mathcal{G}$ with underlying graph $K_{1,m}$ ($m \ge 1$) and arbitrary lifetime $T \ge 1$:
     $$\mathrm{OPT}(\mathcal{G}) = \begin{cases} m + 1 & \text{if } \bigcup_{t=1}^T E_t = \emptyset, \\ m & \text{otherwise.} \end{cases}$$
   - Exhaustively verified across all `144` temporal stars for $(m, T) \in \{(2,2), (3,2), (2,3)\}$, completing the sharp depth dichotomy: depth $\le 1$ is $O(1)$ / $O(mT)$ closed-form, depth $\ge 2$ is NP-complete.

2. **Theorem 2 (`leftWall` Refutation on Cycles + Distributive-Lattice Strongly Polynomial Algorithm for ALL Temporal Cycles $C_n$ $\implies$ Complete $\Delta \le 2$ Tractability!):**
   - **Refutation of `lem:leftWall` on $C_n$:** For every $n \ge 4$, the rotating single-edge temporal cycle $\mathcal{C}_n^{\mathrm{rot}}$ with exact minimum lifetime $T = n + 1$ ($E_t = \{(v_{(-t)\bmod n}, v_{(-t+1)\bmod n})\}$) achieves $\mathrm{OPT} = n - 1$, yet **NO vertex can remain occupied throughout $[1..T]$** (brute-force verified on $C_4..C_6$, lattice-verified through $C_{10}$, plus minimal $T = 2$ $C_4$ witness).
   - **Distributive Lattice of Universal-Cover Walks:** Lifting $C_n$ to its $n$-periodic universal cover $\mathbb{Z}$, the set $\mathcal{W}$ of valid temporal walks is closed under pointwise $\min$ and $\max$ (forming a distributive lattice), and the leftmost-next-token operator $\mathcal{L}: \mathcal{W} \to \mathcal{W}$ is monotone and $n$-shift-equivariant ($\mathcal{L}(W + n) = \mathcal{L}(W) + n$).
   - **Exact Fixed-Point Characterization & Strongly Polynomial Algorithm:** $C_n$ admits a reconfigurable sequence of size $k$ **iff** $\exists W \in \mathcal{W}_{[0, n-1]}$ with $\mathcal{L}^k(W) \le W + n$. Starting from the leftmost walk $Z^{(0)}$ at $0$ and iterating $Z^{(r+1)} = \max(Z^{(r)}, \mathcal{L}^k(Z^{(r)}) - n)$ with single-coordinate rejection test $Z^{(r)}[1] \ge n$ is **sound, complete, and halts in at most $T(n + T - 2) + 1$ iterations** ($O(k T^2(n+T))$ decision; $O(n T^2(n+T)\log n)$ optimization via binary search on $k$).
   - **Cross-checked against exact brute-force DP across `192` exhaustive $C_3$ ($T=2$) instances + `1,800` deterministic pseudo-random $C_3..C_6$ instances: `0` mismatches!**
   - **Corollary:** Combined with Adamson's $O(nT)$ path algorithm, **EVERY temporal graph with underlying maximum degree $\Delta(U(\mathcal{G})) \le 2$ is solvable in strongly polynomial time.**

3. **Theorem 3 (Exact Sharp Tightening of Adamson's Theorem 2 Depth-2 NP-Completeness Reduction):**
   - Tightening the leaf-dominance and private-triple inequalities in Adamson's depth-2 proof cuts $L$ from $n + 2$ to the exact sharp minimum **$L' = n - k + 3$** and $R$ from $n(n+2) + 2$ to the exact sharp minimum **$R' = (n - k)(n - k + 3) + 2$** (both proved sharp: $L'-1$ and $R'-1$ fail equality, verified across all `5,050` pairs $1 \le k \le n \le 100$ and proved universally in Lean 4).
   - Cuts BOTH private vertex count $P = 3R|E|$ AND lifetime $T = 4R|E| + 1$ by **`3.85x` at $(n,k)=(100,50)$** (asymptotically `4x` at $k = n/2$) and **`14.53x` at $(n,k)=(100,75)$** (asymptotically `16x` at $k = 3n/4$).

4. **Theorem 4 (Exact Snapshot-Reordering Separation on Connected Temporal Paths $P_{2m}$):**
   - For all temporal graphs, $\alpha(U(\mathcal{G})) \le \mathrm{OPT}(\mathcal{G}) \le \min_{t \in [T]} \alpha(G_t)$.
   - Taking the **exact same $2m - 1$ single-edge snapshots** covering every edge of connected $P_{2m}$ once ($\alpha(P_{2m}) = m$, $\min_t \alpha(G_t) = 2m - 1$):
     - **Sequential order** $(v_1, v_2), (v_2, v_3), \dots, (v_{2m-1}, v_{2m})$ achieves **$\mathrm{OPT} = 2m - 1$**;
     - **Odd-then-even order** $(v_1, v_2), (v_3, v_4), \dots, (v_{2m-1}, v_{2m}), (v_2, v_3), \dots, (v_{2m-2}, v_{2m-1})$ achieves **$\mathrm{OPT} = m$** (via disjoint-pair invariance across snapshots $1..m$).
   - Proves that pure snapshot permutation swings `TISR` across the entire theoretically possible factor $(2m - 1)/m \to 2$ (verified for $m = 2..20$).

## Verification & Reproducibility

```bash
python -W error contributions/2026-12-02_temporal_is_reconfig_sharp/src/verify_temporal_is_reconfig_sharp.py
lean -DwarningAsError=true contributions/2026-12-02_temporal_is_reconfig_sharp/lean/TemporalISReconfigSharp.lean
```

- **Python verifier:** `OVERALL: ALL PASS`, SHA-256 `3286f9e771f9e0f2d2ea16dd55c34365ed75589d5a2a61c3696e15765d111f80`.
- **Lean 4.36.0 (`-DwarningAsError=true`):** `EXIT=0`, `14/14` theorems (`0 Classical.choice`, `0 sorry`, `0 warnings`, `2.13s`).
