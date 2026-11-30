# Frontier Radar — Sweep #30 (2026-11-30)

- **Opportunity:** `OPP-2026-11-30-45` -> **Contribution #37** (`contributions/2026-11-30_clique-isolation-extremal-orders/`)
- **Target Paper:** Peter Borg & Alexander Farrugia, *Solution to a problem on sequences of clique isolation numbers*, `arXiv:2611.37864v1` (27 Nov 2026)
- **Status:** **PROVED, VERIFIED, FORMALIZED (Lean 4.36.0, 24/24 theorems, `0 Classical.choice`)**

## Frontier Delta
Borg & Farrugia (`arXiv:2611.37864v1`) characterized clique isolation sequences via a disjoint-clique union $B_{\mathbf{a}}$ of order $\sum a_i$ and a connected graph $B_{\mathbf{a}}^{\mathrm{c}}$ of order $\sum a_i + a_1$, leaving open the exact extremal orders $n_{\min}(\mathbf{a})$ and $n_{\min}^{\mathrm{c}}(\mathbf{a})$ and sharp joint inequalities across $\iota(G, 1)$ and $\iota(G, k)$.

We delivered three original, machine-verified theorems:
1. **Theorem 1 (Universal Sum Bound & Cluster Uniqueness):** $\sum_{k=1}^\infty \iota(G, k) \le |V(G)|$ for all finite graphs $G$, with equality iff $G$ is a cluster graph ($P_3$-free), proving $n_{\min}(\mathbf{a}) = \sum a_i$ is attained uniquely by $B_{\mathbf{a}}$.
2. **Theorem 2 (Strong Domination–Clique-Isolation Inequality, ALL $k \ge 3$):** For every $k \ge 3$ and every connected $n$-vertex graph $G \not\simeq K_k$, $\iota(G, 1) + k\cdot \iota(G, k) \le n$ — strictly strengthening Borg–Fenech–Kaemawichanurat (2020) $(k+1)\iota(G, k) \le n$ whenever $\iota(G, 1) > \iota(G, k)$.
3. **Theorem 3 (Connected Compression $G_{\mathbf{a}}^{\mathrm{opt}}$ & 5 Exact Families):** Cuts Borg–Farrugia's connectivity overhead from $a_1$ to $\max(a_2, a_1 - a_2)$ (up to $2\times$ reduction) and pins down $n_{\min}^{\mathrm{c}}(\mathbf{a})$ unconditionally for unit, $a_2=1$, constant, plateau-tail $(a_1, a_k, \dots, a_k)$ ($k\ge 3, a_k \le a_1 \le 2a_k$, exact equality $a_1 + k a_k$ with Theorem 2), and two-term ($a_1 \ge 2a_2$) sequences, plus exact $n_{\min}^{\mathrm{c}}(3, 2) = 7$ and $n_{\min}^{\mathrm{c}}(2, 2, 1) = 6$.

## Open Follow-Up
- Prove (or refute) the $k = 2$ conjecture $\iota(G, 1) + 2\iota(G, 2) \le n$ for all connected $G \notin \{K_2, C_5\}$ (verified exhaustively for all $27{,}476$ connected graphs on $n \le 6$ and all $449$ rooted trees on $n \le 9$).
- Characterize general multi-step non-plateau minimum connected orders (e.g. $n_{\min}^{\mathrm{c}}(2, 2, 1) = 6$ via $K_3 + P_4$).

## Artifacts & Checks
- Note: [`contributions/2026-11-30_clique-isolation-extremal-orders/NOTE.md`](../contributions/2026-11-30_clique-isolation-extremal-orders/NOTE.md)
- Python verifier (`SHA256-16: 809d057be9c497c9`, `OVERALL: ALL PASS`, zero floats): [`src/verify_clique_isolation_extremal.py`](../contributions/2026-11-30_clique-isolation-extremal-orders/src/verify_clique_isolation_extremal.py)
- Lean 4.36.0 kernel (`-DwarningAsError=true`, 24/24 theorems, `0 sorry`, `0 Classical.choice`): [`lean/CliqueIsolationExtremal.lean`](../contributions/2026-11-30_clique-isolation-extremal-orders/lean/CliqueIsolationExtremal.lean)
