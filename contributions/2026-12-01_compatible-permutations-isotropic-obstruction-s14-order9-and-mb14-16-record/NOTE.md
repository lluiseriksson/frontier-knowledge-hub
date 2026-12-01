# Compatible Permutations & Schur-Complement Extensions: Universal Isotropic-Subspace Cycle-Count Obstruction, Exact `S_14` Order-9 Resolution, & Strict `Mb(14), Mb(15) >= 16` Improvement

- **Author:** Lluis Eriksson (`editor@airr.science`)
- **Date:** 2026-12-01
- **License:** CC-BY-4.0 (note), MIT (code & Lean 4 formalization)
- **Target Paper:** *Compatible permutations by Schur-complement extensions and their applications to NOMA codebooks and MUBs* ([`arXiv:2611.40762`](https://arxiv.org/abs/2611.40762))

---

## 1. Background & Open Gaps Addressed

For a permutation $\pi \in S_n$ with Hamiltonian path adjacency matrix $A_\pi \in \mathbb{F}_2^{n \times n}$, two permutations $\pi, \sigma \in S_n$ are *compatible* if $Q_\pi + Q_\sigma$ is bent (equivalently $\mathrm{rank}_{\mathbb{F}_2}(A_\pi + A_\sigma) = n$ for even $n$) or near-bent ($\mathrm{rank}_{\mathbb{F}_2}(A_\pi + A_\sigma) = n - 1$ for odd $n$). Let $\mathrm{Mb}(n)$ denote the maximum size of a pairwise compatible set in $S_n$.

In `arXiv:2611.40762`, `Theorem thm:$18$` and `Corollary cor:uniform15` establish $\mathrm{Mb}(n) \ge 18$ for all $n \ge 10$ **except $n \in \{14, 15\}$**, where only $\mathrm{Mb}(14) \ge 15$ and $\mathrm{Mb}(15) \ge 15$ (plus $\mathrm{Mb}(8) \ge 15$) are achieved via order-5 matching (`Table tab:seed14`) rather than the order-9 matching used for $n \in \{10, 12, 16, 18, 24\}$.

We resolve **why** order-9 cyclic orbit matchings fail uniquely at $n = 14$, classify all `134` non-identity cyclic symmetry groups in $S_{14}$, and **strictly improve** both exceptional lower bounds to $\mathrm{Mb}(14) \ge 16$ and $\mathrm{Mb}(15) \ge 16$.

---

## 2. Main Results

### Theorem 1 (Universal Isotropic-Subspace Cycle-Count Rank Obstruction)
Let $G$ be **any** simple graph on $[n]$ with $\mathbb{F}_2$-adjacency matrix $A_G$, and let $\tau \in S_n$ be **any** permutation having $f$ fixed points $F$ and $c$ non-trivial cycles $C_1, \dots, C_c$ (so $\#\mathrm{cycles}(\tau) = f + c$). Let $M = A_G + A_{\tau(G)} \in \mathbb{F}_2^{n \times n}$. Then the $(f + c)$-dimensional subspace
$$U = \mathbb{F}_2^F \oplus \mathrm{span}_{\mathbb{F}_2}\{\mathbf{1}_{C_1}, \dots, \mathbf{1}_{C_c}\}$$
is **totally isotropic** for $M$: $u^T M v = 0$ for all $u, v \in U$ (since $M_{u,v} = 0$ on $F \times F$, $(M \mathbf{1}_{C_j})_u = 2 \sum_{w \in C_j} A_{u,w} = 0$, and $\mathbf{1}_{C_i}^T M \mathbf{1}_{C_j} = 2 \sum_{x \in C_i, y \in C_j} A_{x,y} = 0$ in $\mathbb{F}_2$). Consequently:
$$\mathrm{rank}_{\mathbb{F}_2}(A_G + A_{\tau(G)}) \le 2\bigl(n - \#\mathrm{cycles}(\tau)\bigr).$$
In particular, **no** cyclic subgroup $\langle \theta \rangle \le S_n$ possessing a non-identity power $\tau = \theta^k$ with $\#\mathrm{cycles}(\tau) > n/2$ can ever admit a self-compatible orbit.

### Theorem 2 (Universal $n \equiv 2 \pmod 4$ Involution Parity Obstruction & Exact Resolution of the $S_{14}$ Order-9 Exception)
1. **Even-Order No-Go for $n \equiv 2 \pmod 4$:** If $n = 4m + 2$ and $\tau \in S_n$ is any involution ($t \ge 1$ transpositions, $f = n - 2t$ fixed points):
   - If $f \ge 1$, then $\#\mathrm{cycles}(\tau) = t + f > 2m + 1 = n/2$, so $\mathrm{rank}_{\mathbb{F}_2}(M) \le n - 2f < n$ by Theorem 1.
   - If $f = 0$, then $t = 2m + 1$ is odd; on $W = \ker(I + P_\tau) = \mathrm{Im}(I + P_\tau)$, the induced quotient map $v \mapsto (I + P_\tau) A_G v$ is represented by a $t \times t$ alternating matrix over $\mathbb{F}_2$, which has even rank $\le 2m < 2m + 1$, forcing $\mathrm{rank}_{\mathbb{F}_2}(M) \le 4m < n$.
   Hence for every $n \equiv 2 \pmod 4$ (including $n = 6, 10, 14, 18, \dots$), **no** even-order cyclic subgroup $\langle \theta \rangle \le S_n$ can admit a self-compatible orbit.
2. **Exact Algebraic Resolution of the $n = 14$ Order-9 Obstruction:** Every element $\theta \in S_{14}$ of order divisible by $9$ has cycle type $(9, \lambda)$ with $\lambda \vdash 5$ (`7` cycle types total). Raising $\theta$ to the power $|\theta|/3$ yields a permutation $\tau$ with $3$ three-cycles on the $9$-cycle plus $5$ fixed points on the remaining $5$ vertices (since no cycle in $\lambda \vdash 5$ has length divisible by $9$, and any $3$-cycle in $\lambda$ is fixed by $\theta^3$ — while even-order types also fail the involution parity obstruction!). Thus $\#\mathrm{cycles}(\tau) \ge 3 + 5 = 8 > 7 = 14/2$, forcing $\mathrm{rank}_{\mathbb{F}_2}(A_\pi + A_{\tau(\pi)}) \le 12 < 14$ for **every** $\pi \in S_{14}$. By contrast, $n = 12$ (`Table tab:seed12`, $\#\mathrm{cycles}(\theta^3) = 3 + 3 = 6 = 12/2$) and $n = 16$ (`Table tab:seed16`, $\#\mathrm{cycles}(\theta^3) = 4 + 4 = 8 = 16/2$) sit tightly on the isotropic-subspace boundary.
3. **Complete Classification of $S_{14}$ Cyclic Symmetry Groups:** Out of all `134` non-identity cycle types in $S_{14}$, **129 are provably obstructed**, leaving **exactly 5 admissible cycle types**:
   $$(13, 1),\quad (11, 1, 1, 1),\quad (7, 7),\quad (5, 5, 1, 1, 1, 1),\quad (3, 3, 3, 3, 1, 1).$$

### Theorem 3 (Strict Improvement $\mathrm{Mb}(14) \ge 16$ and $\mathrm{Mb}(15) \ge 16$, Plus Exact $\mathrm{Mb}(5) = 12$ & $S_8$ Maximality)
1. **New Lower Bounds in $S_{14}$ and $S_{15}$:** Using three `(5, 5, 1, 1, 1, 1)` orbits plus one explicit extension `p_16 = [11, 8, 5, 13, 12, 9, 3, 4, 0, 2, 7, 1, 6, 10]` (0-indexed), we construct an explicit **16-element** pairwise compatible set in $S_{14}$ (`120/120` pairwise $\mathbb{F}_2$ adjacency sums have full rank `14`, verified **axiom-free** in Lean 4!). This strictly improves `Theorem thm:$18$`'s $\mathrm{Mb}(14) \ge 15$ to **$\mathrm{Mb}(14) \ge 16$** (yielding `16` MUBs in $\mathbb{C}^{2^{14}}$ and `16 · 2^{14}` low-PAPR NOMA spreading sequences), and by `Corollary cor:oddmain` immediately gives **$\mathrm{Mb}(15) \ge 16 > 15$** as well.
2. **Exact $\mathrm{Mb}(5) = 12$:** Exact Bron–Kerbosch over all `60` undirected Hamiltonian paths of $S_5$ certifies $\mathrm{Mb}(5) = 12$ (compared to `Proposition prop:oddcubic`'s bound $\binom{5}{2}(5-2) = 30$), with an explicit 12-clique (`66/66` pairs of rank `4`) certified axiom-free in Lean 4.
3. **Exhaustive Maximality of `Table tab:self_ext_8` in $S_8$:** Exhaustive scan of all `20,160` undirected Hamiltonian paths in $S_8$ proves that the paper's 15-element self-extendable set `Table tab:self_ext_8` admits **zero** single-path compatible extensions in $S_8$.

---

## 3. Verification & Formalization Artifacts

1. **Zero-Float Pure-Stdlib Python Verifier:** `src/verify_compatible_perms_obstructions.py`
   - AST-audited (`0/0/0`), verifies Theorem 1–2 cycle-type obstruction counts for $n \in \{6, 8, 10, 12, 14\}$ (`129/134` obstructed in $S_{14}$, `7/7` order-divisible-by-9 obstructed), confirms our explicit 16-element $S_{14}$ family (`120/120` rank-14 pairs) and its 15-vertex lift (`120/120` rank-14 pairs in $S_{15}$), certifies exact $\mathrm{Mb}(5) = 12$ over all `60` paths, and exhaustively certifies `0` extensions of `Table tab:self_ext_8` among all `20,160` undirected paths of $S_8$.
2. **Zero-Dependency, Zero-`Classical.choice` Lean 4.36.0 Formalization:** `lean/CompatiblePermsObstructions.lean`
   - Proves universally: the isotropic-subspace rank obstruction bound (`isotropic_rank_bound_obstruction`), the $n \equiv 2 \pmod 4$ involution parity obstruction (`involution_mod4_parity_obstruction`), the universal order-9 $S_{14}$ obstruction & exact $n=12, 16$ boundary tightness (`s14_order9_all_obstructed_and_boundary_tight`), plus **completely axiom-free** finite kernel certificates verifying all `120` pairs of our size-16 $S_{14}$ compatible set (`s14_size16_compatible_set_verified`), all `66` pairs of our exact `Mb(5) = 12` clique (`s5_size12_compatible_set_verified`), and the exact `5/134` admissible cycle-type census of $S_{14}$!

---

## 4. Scope & Honest Boundaries

- Whether $\mathrm{Mb}(14)$ can be pushed further from `16` to `18` (completely eliminating $n \in \{14, 15\}$ as exceptions to $\mathrm{Mb}(n) \ge 18$) via a larger non-order-9 construction (e.g., 4 orbits of `(5,5,1,1,1,1)` or 3 orbits of `(7,7)` or non-cyclic search) remains open.
- Tightening the general odd-dimension cubic upper bound $\mathrm{Mb}(n) \le \binom{n}{2}(n-2)$ (`Proposition prop:oddcubic`) and determining exact $\mathrm{Mb}(n)$ for $n \ge 7$ remain open.
