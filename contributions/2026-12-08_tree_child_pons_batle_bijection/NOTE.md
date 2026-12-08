# Notes on arXiv:2612.08509 — Bijection Between Tree-Child Networks and Augmented Pons--Batle Words

- **arXiv ID:** `2612.08509`
- **Title:** *A bijection between tree-child networks and the Pons--Batle words*
- **Domain:** Phylogenetic Combinatorics / Bijective Enumeration (`math.CO`, `q-bio.PE`)

## Core Mathematical Structure Verified

1. **Prefix-Monotone Pons--Batle Words & Augmented Stack Correspondence (`sec:auxiliary`, `prop:word-auxiliary`):**
   Fix $X = [n]$ ($n \ge 1$) and reticulation count $0 \le r < n$. A word $w \in \mathcal{C}_{n-1,r}$ over alphabet $[n-1]$ has $r$ tripled letters $1,\dots,r$, $n - 1 - r$ doubled letters $r+1,\dots,n-1$, length $2n + r - 2$, and obeys prefix monotonicity: $i < j \implies m_i(u) = 0 \text{ or } m_i(u) \ge m_j(u)$ for every prefix $u$. Pairing with an injective tuple $\alpha \in \operatorname{Inj}([r], X)$ yields $|\mathcal{C}(X, r)| = \frac{n!}{(n-r)!}|\mathcal{C}_{n-1,r}|$. Interpreting $w$ via the stack machine (`prop:word-auxiliary`) bijects cleanly onto labeled auxiliary acyclic multigraphs $\mathcal{A}(X, r)$ with $1$ plant, $n - 1$ bifurcations $(1,2)$, $r$ port-ordered reticulations $(2,1)$, $n - r$ ordinary leaves $(1,0)$, and $2n + r - 1$ total arcs.

2. **Involution Intertwining & Alternating Parity Cancellation (`sec:bridge`, `eq:pivot-intertwining`):**
   On flagged physical vs auxiliary cuts $(P, A)$, swapping root flags $\tau_P, \tau_A$ and flipping the pivot bit $J_P, J_A$ satisfy the intertwining relation $\Phi J_P = J_A \Phi$ and form a $2$-edge-colored $2$-regular multigraph whose components are strictly **even** alternating cycles, allowing exact involution-sign parity matching over isomorphism classes to transfer the bijection to tree-child networks $\mathcal{TC}(X, r)$.

## Verification Artifacts

- **Zero-float exact-Q verifier:** `verify_tree_child_pons_batle.py` (`python -W error`, full stack-automaton encoder + recursive arc-order decoder roundtrip over all small $(n, r)$ up to $n = 4$, `CERT_SHA256` certified).
- **Zero-import Lean 4.36.0 library:** `lean/TreeChildPonsBatleBijection.lean` (`20` constructive `Init`-only theorems in `namespace TreeChildPonsBatleBijection`, `0 sorry`, `0 Classical.choice`, `0 Quot.sound`).
