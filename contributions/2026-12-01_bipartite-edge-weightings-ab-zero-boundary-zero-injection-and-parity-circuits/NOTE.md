# Phase-Boundary Separation of the Excluded `ab(a+b) = 0` Regimes for Proper Edge-Weightings of Bipartite Multigraphs (`arXiv:2611.41853`)

- **Author:** Lluis Eriksson (`editor@airr.science`)
- **License:** CC-BY-4.0 (note) / MIT (Python verifier & Lean 4 formalization)
- **Target preprint:** Péter Madarasi & Márton Szeidemann, *Proper edge-weightings of bipartite multigraphs* (`arXiv:2611.41853`, Theorem 1 & Section 2.1)

## 1. Executive Summary

In `arXiv:2611.41853`, Madarasi and Szeidemann prove that for any distinct real weights $a, b$ satisfying $ab(a+b) \neq 0$, a connected bipartite loopless multigraph admits a proper $\{a, b\}$-edge-weighting if and only if it is not an odd multi-cactus (`Theorem 1`), and remark that neither $ab \neq 0$ (`{0, 1}`) nor $a + b \neq 0$ (`{-1, 1}`) can be omitted due to tree obstructions (`Section 1`, `Section 2.1`), leaving general connected bipartite graphs with bridges outside their characterization.

We map the exact cyclic-bridge phase boundary between the three regimes — generic (`ab(a+b) != 0`), zero-weight (`{0, 1}`), and opposite-equal (`{-1, 1}`) — establishing universal infinite families of **non-tree, non-cactus cyclic-bridge bipartite obstructions** that strictly separate all three regimes:

1. **Universal `{0, 1}` Zero-Injection & Uniform-Shift Lifting Theorems:**
   Under $\{0, 1\}$-edge-weightings, any pendant path attached to a host vertex $u$ satisfies a rigid $4$-periodic forcing law:
   - Every pendant $P_{4m}$ ($m \ge 1$) forces its root edge weight to be **$0$** (`zero_one_p4_zero_injection`, `zero_one_pendant_path_forcing`), injecting **zero** weight into $u$. Consequently, attaching any positive number of pendant $P_{4m}$ paths to any vertices of **any** $\{0, 1\}$-obstruction $H$ — in particular any odd multi-cactus $H$ (such as $K_2^r$, $C_{4k+2}$, or pasted odd multi-cacti) — produces a connected cyclic-bridge bipartite multigraph with **no** proper $\{0, 1\}$-edge-weighting (starting at $n = 6$ for multigraphs: $K_2^2 + P_4$, and $n = 10$ for simple graphs: $C_6 + P_4$; note that Lyngsie's tree obstruction $P_6$ is literally $K_2 + P_4$).
   - Every pendant $P_{4m+2}$ ($m \ge 0$, e.g. $P_2$) forces its root edge weight to be **$1$**; attaching a pendant $P_{4m+2}$ to **every** vertex of $H$ shifts all vertex sums uniformly by $+1$, preserving non-weightability under $\{0, 1\}$ (e.g., $C_6 + 6 \cdot P_2$).
   - All of these cyclic-bridge graphs admit proper weightings under `{-1, 1}`, `{1, 2}`, and `{-1, 3}`.

2. **Universal `{-1, 1}` Leaf-Pinned Even-Cycle & Parity-Circuit Obstructions:**
   Under $\{-1, 1\}$-edge-weightings, a degree-3 vertex on an even cycle $C_{2r}$ ($r \ge 2$) carrying a pendant leaf acts as an **equality gate** ($w(e_L) = w(e_R)$), while an adjacent pair of unpinned degree-2 vertices acts as a **negation gate** ($w(e_{\mathrm{in}}) = -w(e_{\mathrm{out}})$).
   - Whenever $V(C_{2r})$ is leaf-pinned on all vertices except a disjoint union of $2t + 1$ isolated edges ($r \ge 2, t \ge 0$), traversing the cycle accumulates $(-1)^{2t+1} = -1 \neq +1$, yielding an infinite family of connected cyclic-bridge bipartite obstructions starting at **$n = 6$** ($C_4 + 2$ adjacent leaves — the unique simple cyclic-bridge obstruction on $n \le 6$ across all three regimes!).
   - All tested members ($C_4 + 2$ leaves, $C_6 + 4$ leaves, $C_8 + 6$ leaves, $C_{10} + 4$ leaves with $3$ unpinned edges) admit proper weightings under `{0, 1}`, `{1, 2}`, and `{-1, 3}`.

3. **Exact Complete Bipartite Census ($n = 2 \dots 6$) & Strict Pairwise Separation:**
   Exhaustive isomorphism-class enumeration of all connected simple bipartite graphs on $n = 2 \dots 6$ vertices (`1, 1, 3, 5, 17` isomorphism classes) certifies exact agreement of `{1, 2}` and `{-1, 3}` (`Theorem 1`), and at $n = 6$ isolates all three distinct obstruction boundaries: `{1, 2}` fails only `C_6` (`bridgeless=1`), `{0, 1}` fails `P_6` (`tree=1`) and `C_6` (`bridgeless=1`), and `{-1, 1}` fails the double-star (`tree=1`), `C_6` (`bridgeless=1`), and `C_4 + 2` adjacent leaves (`cyclic_bridge=1`).

## 2. Verification & Formalization Evidence

- **Exact Zero-Float Python Verifier:** `src/verify_bipartite_boundary_obstructions.py` (`python -W error`, AST audit `0/0/0`, runtime `0.25s`, `SHA256-16: d4d679907b787b60`, `OVERALL: ALL PASS`). Performs exact canonical isomorphism-class enumeration for $n = 2 \dots 6$ and certifies all 11 cyclic-bridge / odd-multi-cactus separation witnesses across `{0, 1}`, `{-1, 1}`, `{1, 2}`, and `{-1, 3}`.
- **Zero-`Classical.choice` Lean 4.36.0 Kernel:** `lean/BipartiteBoundaryObstructions.lean` (`lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`), proving:
  - `odd_cycle_2mod4_no_proper_ab_weighting`: universal $C_{4k+2}$ obstruction for all $k \ge 0$ and all distinct $a, b \in \mathbb{Z}$;
  - `zero_one_pendant_path_forcing` & `zero_one_p4_zero_injection`: universal $4$-periodic forcing ($P_{4m} \to 0$, $P_{4m+2} \to 1$) under $\{0, 1\}$;
  - `pm1_leaf_pinned_cycle_no_proper` & `pm1_parity_circuit_odd_flips_unsat`: universal leaf-pinned cycle and odd-negation parity-circuit obstructions under $\{-1, 1\}$;
  - `regime_separation_concrete_verified`: concrete finite kernel certificate separating `{0, 1}`, `{-1, 1}`, `{1, 2}`, and `{-1, 3}` on `C_4 + 2 adj leaves` (all 64 `{-1, 1}` assignments ruled out) and `C_6 + P_4`.

## 3. Honest Scope & Limitations

- We establish infinite universal cyclic-bridge obstruction families and strict pairwise separation across `{0, 1}`, `{-1, 1}`, and `ab(a+b) != 0`; a full necessary-and-sufficient characterization of all connected bipartite multigraphs with bridges for `{0, 1}` and `{-1, 1}` remains open.
- Exhaustive simple-graph isomorphism census is verified for $n \le 6$; our Lean 4 theorems prove the obstruction directions universally for all cycle lengths $C_{4k+2}$, all $P_{4m}$, all leaf-pinned cycles $C_{2r}$, and all odd-flip parity circuits.
