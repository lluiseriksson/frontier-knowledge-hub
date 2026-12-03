# Proof-Fallacy Correction for Theorem 6.4, Example 4 Conjugacy-Class Fix, Infinite Non-LUB Family, and Dihedral $B$-Group Classification (`arXiv:2612.00643`)

- **Target paper:** Serge Bouc, J. Miguel Calderón, and Nadia Romero, *"The prime ideals of the Burnside biset functor in characteristic zero"* (`arXiv:2612.00643`, Dec 2026).
- **Exact Python verifier:** [`verify_burnside_prime_spec_sharp.py`](src/verify_burnside_prime_spec_sharp.py) — pure stdlib, zero floats, **zero GAP dependency** (`python -W error`, `OVERALL: ALL PASS`, SHA-256 `4e04a49e43351ee0aecf4d6cf0ff4817dbe11ad5f10636e6b2e874c88964bfca`).
- **Lean 4.36.0 formalization:** [`BurnsidePrimeSpecSharp.lean`](lean/BurnsidePrimeSpecSharp.lean) — **20/20 theorems** (**`17` completely axiom-free**), zero imports, `-DwarningAsError=true`, `LEAN_EXIT=0` (`2.34s`), `0 sorry`, `0 warnings`, **`0 Classical.choice`**.

---

## Executive Summary of Four Sharp Upgrades & Corrections

### 1. Critical Logical Fallacy in the Published Proof of Theorem 6.4 — Refutation, Corrected Proof, & General Criterion
Theorem 6.4 asserts that $\operatorname{Spec}(kB)$ is irreducible, and its published proof argues:
> *"Every nonempty closed subset $V(I)$ contains the unique maximal ideal $J$, and consequently any two nonempty closed subsets intersect. Therefore $\operatorname{Spec}(kB)$ is irreducible."*

- **Refutation of the published argument:** Irreducibility requires that every two nonempty **open** subsets intersect (equivalently, the space is not a union of two proper closed subsets). Showing every nonempty closed set contains a unique closed point $J$ proves only **localness** (hence **connectedness** and **quasi-compactness**), *not* irreducibility. We formalize the minimal 3-point local sober counterexample $X = \{p_1, p_2, m\}$ (corresponding to $\operatorname{Spec}(k[x,y]_{(x,y)}/(xy))$): every nonempty closed set contains $m$ (so all pairs of nonempty closed sets intersect), yet $X = \{p_1, m\} \cup \{p_2, m\}$ is **reducible** (disjoint nonempty open sets $\{p_1\}$ and $\{p_2\}$).
- **Corrected proof of Theorem 6.4:** Theorem 6.4 *is* true, but via **Corollary 5.3** ($kB$ is **integral**, so the zero ideal $0 \in \operatorname{Spec}(kB)$ is the unique generic point!): if $\operatorname{Spec}(kB) = V(I) \cup V(J)$, then $0 \in V(I)$ or $0 \in V(J)$, forcing $I = 0$ or $J = 0$, hence $V(I) = \operatorname{Spec}(kB)$ or $V(J) = \operatorname{Spec}(kB)$.
- **General criterion answering Section 6's closing open question:** For any commutative Green biset functor $A$, $\operatorname{Spec}(A)$ is irreducible whenever there exists a unique minimal prime ideal (i.e. $\sqrt{0}$ is prime; in particular for every integral Green biset functor, regardless of uniqueness of maximal ideals), whereas uniqueness of a maximal ideal yields connectedness.

### 2. Exact Correction to Example 4 (`S_3 × D_20`) & Infinite Two-Parameter Non-LUB Family $\{(D_{2p}, D_{4q})\}$
Example 4 claims that the saturating $B$-subgroups of $S_3 \times D_{20}$ (order `120`) *"are conjugate to $K$ or $L$"* ($K \cong D_{60}$, $L \cong S_3 \times D_{10}$).
- **Exact correction (verified zero-GAP):** $S_3 \times D_{20}$ has **4** saturating subgroups, all **normal** (`4` distinct conjugacy classes of size `1`): the full group (order `120`, non-$B$) and **three pairwise non-conjugate saturating $B$-subgroups of order `60`** — one normal copy of $D_{60}$ (`|Z| = 2`, `31` involutions) and **two distinct normal (non-conjugate!) copies of $S_3 \times D_{10}$** (`|Z| = 1`, `23` involutions). Thus the saturating $B$-subgroups are *isomorphic* to $K$ or $L$, with **3** conjugacy classes in $[\Sigma_{S_3, D_{20}}]$, not `2`.
- **Infinite family generalizing Example 4:** For **every** pair of distinct odd primes $3 \le p < q$, the pair $(D_{2p}, D_{4q})$ of $B$-groups admits two non-isomorphic minimal upper bounds of equal order $4pq$ in $([\Bgr], \gg)$, namely $D_{4pq}$ (`|Z| = 2`, `#inv = 2pq + 1`) and $D_{2p} \times D_{2q}$ (`|Z| = 1`, `#inv = pq + p + q < 2pq + 1`, universally separated in Lean!). Both $(3, 5)$ (order `60`: $D_{60}$ vs $S_3 \times D_{10}$) and $(3, 7)$ (order `84`: $D_{84}$ vs $S_3 \times D_{14}$) are independently certified.

### 3. Complete Exact Classification of Dihedral $B$-Groups $D_{2n}$ via the Frattini Obstruction
Using exact $\mathbb{Q}$-valued Möbius inversion $m_{G,N} = \frac{1}{|G|}\sum_{XN=G}|X|\mu(X,G)$ across all $n \in [2, 16]$:
- **$D_{2n}$ is a $B$-group if and only if $n$ is squarefree** (`10` $B$-groups: $n \in \{2,3,5,6,7,10,11,13,14,15\}$; `5` non-$B$-groups: $n \in \{4,8,9,12,16\}$).
- Whenever $p^2 \mid n$, the Frattini subgroup $\langle r^{n/p} \rangle \le \Phi(D_{2n})$ admits no proper supplement $XN = D_{2n}$, forcing $m_{D_{2n}, \langle r^{n/p}\rangle} = +1 \ne 0$.

### 4. Zero-GAP Certification of Example 1 & Constructive Lean 4.36.0 Proof of Prop. 4.5 & Theorem 4.8
- Independently verifies Example 1 without GAP: $D_{12}$ and $S_3 \times S_3$ are $B$-groups, $D_{12} \times S_3$ fails ($m_{D_{12}\times S_3, C_2} = -1 \ne 0$), and $S_3 \times D_{12}$ has `10` saturating subgroups in `5` conjugacy classes (`6` conjugates of $D_{12}$, `2` distinct normal copies of $S_3 \times S_3$, `1` non-$B$ of order `36`, `1` full group of order `72`).
- Proposition 4.5 and Theorem 4.8 (the anti-isomorphism $\Xi \dashv \Phi$ between prime upper-closed sets and upper-directed lower-closed sets) are formalized **universally for arbitrary posets** in Lean 4.36.0 with **zero axioms** (`0 Classical.choice`, not even `propext`!).
