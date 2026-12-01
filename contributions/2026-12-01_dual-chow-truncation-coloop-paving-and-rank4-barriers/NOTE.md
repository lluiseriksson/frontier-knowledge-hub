# Dual Chow Polynomials Beyond Paving Matroids: Universal Truncation–Augmentation Equivalence, All-Rank Paving-Plus-Coloop Extensions, High-Rank Branch Barriers, Rank-4 Asymptotic Sharpness, Non-Diamond Rigidity, and Exact Co-Paving Closed Forms

**Author:** Lluis Eriksson (`editor@airr.science`)  
**Date:** 2026-12-01  
**Contribution:** #63 (Sweep #54, `OPP-2026-12-01-71`)  
**Primary Frontier Target:** Y. Liu, L. Wang, & Q. Xiao, *Real-rootedness of dual Chow polynomials of paving matroids*, [`arXiv:2611.40956v1`](https://arxiv.org/abs/2611.40956v1) (2026-11-30), building on A. Caiolo, L. Ferroni, & L. Hoster (CFH26) and Hoster–Stump refined Eulerian polynomials.  
**License:** CC-BY-4.0 (note & exposition); MIT (Python verifier & Lean 4.36.0 kernel).

---

## Executive Summary & Honest Scope

Liu, Wang, & Xiao ([`arXiv:2611.40956v1`](https://arxiv.org/abs/2611.40956v1), Theorem 1.2) proved that for every finite **paving** matroid $M$, both the dual Chow polynomial $\mathrm{H}^*_M(x)$ and the dual right augmented Chow polynomial $\mathrm{F}^*_M(x)$ have only negative real zeros and satisfy $\mathrm{H}^*_M(x) \preceq \mathrm{F}^*_M(x)$, confirming Caiolo–Ferroni–Hoster Conjecture 7.3 on paving matroids.

This contribution delivers **four tightly integrated exact results** pushing strictly beyond paving matroids while honestly charting the exact structural barriers:

1. **Theorem 1 (Universal Truncation–Augmentation Identity for ALL Graded Posets & Matroids):**
   For every finite bounded graded poset $P$ of rank $r \ge 2$ and its corank-1 truncation $\operatorname{Tr}_{r-1}(P)$ (removing coatoms),
   $$\widetilde{\Gamma}_P(z) = \Gamma_P(z) + z\,\Gamma_{\operatorname{Tr}_{r-1}(P)}(z), \qquad \mathrm{F}^*_P(x) = (1+x)\mathrm{H}^*_P(x) + x\,\mathrm{H}^*_{\operatorname{Tr}_{r-1}(P)}(x).$$
   Consequently, Caiolo–Ferroni–Hoster's interlacing $\mathrm{H}^*_P \preceq \mathrm{F}^*_P$ is strictly equivalent (via `2611.40956v1` Prop. 2.4 & Brändén Lemma 2.2(iii)) to **truncation interlacing** $\Gamma_{\operatorname{Tr}_{r-1}(P)}(z) \preceq \Gamma_P(z)$, generalizing `2611.40956v1` Lemma 3.3 from paving matroids to **all** matroids and bounded graded posets.

2. **Theorem 2 (All-Rank Non-Paving Extension to Paving-Plus-Coloop Matroids $M \oplus \mathsf{U}_{1,1}$, Sparse-Paving Full Interlacing, & Exact $r=35$ High-Rank Branch Barrier):**
   - **Exact Dual-Deletion & Summation-by-Parts Identities** for Hoster–Stump refined Eulerian polynomials $g_i = p_{r-1,i}^{[r-1]\setminus\{1\}}$ and $f_i = p_{r-1,i}^{\{1\}\subseteq[r-1]}$:
     $$p_{r-1,i}^{\{1\}\subseteq[r-1]}(z) = z \sum_{j=0}^{i-1} p_{r-2,j}^{[r-2]\setminus\{1\}}(z), \qquad z\,\Gamma_{\mathsf{U}_{r-1,h}}(z) = \sum_{i=1}^{r-1}\binom{h-1-i}{r-1-i}\, f_i(z).$$
   - **Exact All-Rank Positive Expansion for $M \oplus \mathsf{U}_{1,1}$:** For EVERY paving matroid $M$ of rank $r \ge 2$ on $n$ elements with stressed hyperplanes $\mathcal{H}(M)$,
     $$\Gamma_{M \oplus \mathsf{U}_{1,1}}(z) = \sum_{i=0}^{r-2} V_i\, g_i(z) + \sum_{i=1}^{r-1}\!\left(V_{i-1} + \binom{n-1-i}{r-1-i}\right) f_i(z),$$
     where $V_i = \sum_{k=0}^i\big[\binom{n-1-k}{r-1-k} - \sum_{H \in \mathcal{H}(M)}\binom{|H|-1-k}{r-1-k}\big] > 0$ (`2611.40956v1` Prop. 4.5) and the negative hyperplane sum cancels identically in every $f_i$-coefficient (`coloop_paving_positive_cancellation`). Since $(g_0,\dots,g_{r-2},f_1,\dots,f_{r-1})$ is an interlacing sequence (Hoster–Stump Thm. 3.3), **$\mathrm{H}^*_{M \oplus \mathsf{U}_{1,1}}(x)$ has only negative real zeros unconditionally for every paving matroid $M$ of every rank $r \ge 0$** (the first all-rank non-paving family strictly beyond `2611.40956v1` Theorem 1.2).
   - **Unconditional All-Rank $S/W$ Identity ($\Gamma_{M+e} \preceq G_0$ for ALL Paving $M$):** Writing $\Gamma_{M \oplus \mathsf{U}_{1,1}} = G_0 + F_0$ and $\operatorname{Tr}_r(M \oplus \mathsf{U}_{1,1}) = M + e$ (free extension) in normalized simplex coordinates $\Phi_j = \lambda_0 + \sum_H \lambda_H \phi_j(|H|)$ and $\phi_j = \phi_j(n)$, our exact 3-term commutative-ring polynomial identity (`coloop_paving_sw_term_identity` & `coloop_paving_sw_monotonicity_all_j`) proves $s_j w_{j+1} \le s_{j+1} w_j$ for **all** $r \ge 2$ and **all** paving matroids $M$, establishing $\Gamma_{M+e}(z) \preceq G_0(z)$ unconditionally.
   - **Unconditional Full Interlacing for ALL Sparse Paving Matroids ($M \oplus \mathsf{U}_{1,1}$):** Whenever $M$ is sparse paving (every stressed hyperplane has $|H| = r$), $\phi_i(r) = 1/r$ is constant in $i$, so $\Phi_i \equiv C$ is constant and `sparse_paving_wd_monotonicity_all_j` yields $w_j d_{j+1} \le w_{j+1} d_j$ unconditionally for **all** $r \ge 2$, proving **$\mathrm{H}^*_{M \oplus \mathsf{U}_{1,1}}(x) \preceq \mathrm{F}^*_{M \oplus \mathsf{U}_{1,1}}(x)$ and real-rootedness of $\mathrm{F}^*_{M \oplus \mathsf{U}_{1,1}}(x)$** for every sparse paving matroid $M$ of every rank $r \ge 0$.
   - **Honest High-Rank Barrier ($r \ge 35$):** On the general paving simplex, the split-branch sufficient condition $w_{j+1} d_j \ge w_j d_{j+1}$ holds through $r \le 34$, but **fails** starting at $(r, n, h, j) = (35, 700, 105, 1)$ with exact rational witness $\lambda_h = 4/5, \lambda_0 = 1/5$ (certified in `verify_dual_chow_extensions.py`). Thus proving full interlacing $\mathrm{H}^*_{M \oplus \mathsf{U}_{1,1}} \preceq \mathrm{F}^*_{M \oplus \mathsf{U}_{1,1}}$ for arbitrary high-rank non-sparse paving matroids requires coupling $G_0 + F_0$ rather than bounding $F_0$ independently.

3. **Theorem 3 (Rank-4 Universal Identity, $\beta(1,3)$-Only Failure, & Asymptotic $1 - O(1/q)$ Sharpness Across Three Infinite Non-Paving Linear Families):**
   - For every simple rank-4 matroid $M$,
     $$\beta_M(1,2,3) = \sum_{H \in \mathcal{L}_3}(|H|-1)(\ell_H - 1) - (W_1 - 1)(W_2 - 1), \qquad \mathrm{H}^*_M \preceq \mathrm{F}^*_M \iff \beta(1,2,3)\,\beta(2) \le \big(\beta(2,3) + \beta(1,3)\big)\,\beta(1,2).$$
   - Across **three distinct infinite non-paving linear families** — parallel affine planes $\mathrm{AP}_2(q)$ in $\mathrm{PG}(3,q)$, hyperbolic quadrics $Q^+(3,q)$, and Hermitian surfaces $H(3,q^2)$ in $\mathrm{PG}(3,q^2)$ — we prove for **all** $q \ge 2$ (Lean 4 `rank4_ap2_interlacing_all_q`, `rank4_qplus3_interlacing_all_q`, `rank4_hermitian3_interlacing_all_q`) that:
     1. Both $\beta(1,2,3)\beta(2) < \beta(2,3)\beta(1,2)$ and full interlacing $\mathrm{H}^*_M \preceq \mathrm{F}^*_M$ hold strictly;
     2. The $\beta(1,3)$-only strengthening $\beta(1,2,3)\beta(2) \le \beta(1,3)\beta(1,2)$ **fails** by a factor $\Theta(q)$ (for all $q \ge 3$ on $\mathrm{AP}_2(q)$ & $H(3,q^2)$, and all $q \ge 5$ on $Q^+(3,q)$);
     3. The interlacing ratio $\rho(M) = \frac{\beta(1,2,3)\beta(2)}{(\beta(2,3)+\beta(1,3))\beta(1,2)}$ is **asymptotically sharp ($\to 1^-$)**: $1 - 4/q + O(q^{-2})$ on $\mathrm{AP}_2(q)$ and $Q^+(3,q)$, and **$1 - 1/q + O(q^{-2})$** on $H(3,q^2)$ (with $\beta(2,3)$-only ratio **$1 - 1/q^2 + O(q^{-3})$**!).

4. **Theorem 4 (Smoking-Gun Non-Diamond Rigidity of Dual Chow Polynomials & Exact Corank-2 Nullity-1 Co-Paving Closed Form):**
   - **Non-Diamond Rigidity (`non_diamond_rigidity_rank4_paving_cert`, 0 axioms in Lean 4):** Unlike ordinary Chow polynomials ($\mathrm{H}_{M_1 \oplus M_2} = \mathrm{H}_{M_1} \diamond \mathrm{H}_{M_2}$), $\mathrm{H}^*_{M \oplus \mathsf{U}_{1,1}}(x)$ is **not** determined by $(\mathrm{H}^*_M(x), \mathrm{F}^*_M(x))$. Specifically, on $n = 134$ elements, the two rank-4 paving matroids $M_1$ ($26$ pairwise-disjoint hyperplanes of size $4$ and $5$ of size $6$; $26\cdot 4 + 5\cdot 6 = 134$) and $M_2$ ($19$ pairwise-disjoint hyperplanes of size $5$; $19\cdot 5 = 95 \le 134$) have **identical** $\Gamma_{M_1} = \Gamma_{M_2} = 383230 + 1558780 z$ and $\widetilde{\Gamma}_{M_1} = \widetilde{\Gamma}_{M_2} = 383230 + 1567558 z + 8910 z^2$, yet strictly distinct coloop extensions:
     $$\Gamma_{M_1 \oplus \mathsf{U}_{1,1}}(z) - \Gamma_{M_2 \oplus \mathsf{U}_{1,1}}(z) = -2 z^2, \qquad \mathrm{H}^*_{M_1 \oplus \mathsf{U}_{1,1}}(x) - \mathrm{H}^*_{M_2 \oplus \mathsf{U}_{1,1}}(x) = -2 x^2 \ne 0,$$
     because $[z^2]\Gamma_{M \oplus \mathsf{U}_{1,1}} = [z^2]\widetilde{\Gamma}_M + [z^1]\Gamma_M + (W_3(M) - 1)$ separates $W_3(M_1) = 391911 \ne 391913 = W_3(M_2)$.
   - **Exact Corank-2 Nullity-1 Co-Paving Closed Form:** For every $r \ge 3$ and every $n \ge r + 1$, direct flat-chain affine linearity in $m = n - r + 1$ with boundary evaluations at $m = 0$ ($+x\,\mathrm{H}^*_{\mathsf{U}_{r-2,r-1}}(x)$) and $m = 1$ ($A_r(x)$) proves (`corank2_nullity1_copaving_affine_interp`):
     $$\mathrm{H}^*_{\mathsf{U}_{r,n}}(x) - \mathrm{H}^*_{\Lambda_{r,n; r-2, r-1}}(x) = (n - r + 1)\, A_r(x) - (n - r)\, x\,\mathrm{H}^*_{\mathsf{U}_{r-2, r-1}}(x),$$
     extending additively to every compatible family $\mathcal{F}$ of corank-2 nullity-1 stressed flats with $|F_1 \cap F_2| \le r - 4$.

---

## Proof Outlines

### Proof of Theorem 1 (Universal Truncation–Augmentation)
In the CFH26 flag-$h$ expansion (`2611.40956v1` Eqs. (2.2)–(2.3)), stable subsets $S \subseteq [r-1]$ partition into those with $r - 1 \notin S$ (yielding $\Gamma_P(z)$) and those with $r - 1 \in S$. When $r - 1 \in S$, stability forces $r - 2 \notin S$, so $S' = S \setminus \{r-1\}$ ranges over all stable subsets of $[r-3]$, with $|S| = |S'| + 1$ and $[r-1] \setminus S = [r-2] \setminus S'$. Since $\alpha_{\operatorname{Tr}_{r-1}(P)}(T) = \alpha_P(T)$ for every $T \subseteq [r-2]$, we have $\beta_P([r-2] \setminus S') = \beta_{\operatorname{Tr}_{r-1}(P)}([r-2] \setminus S')$, giving $\widetilde{\Gamma}_P(z) = \Gamma_P(z) + z\,\Gamma_{\operatorname{Tr}_{r-1}(P)}(z)$ identically. Applying `truncation_augmentation_term_identity` to every term gives $\mathrm{F}^*_P(x) = (1+x)\mathrm{H}^*_P(x) + x\,\mathrm{H}^*_{\operatorname{Tr}_{r-1}(P)}(x)$.

### Proof of Theorem 2 ($M \oplus \mathsf{U}_{1,1}$ & Sparse-Paving Full Interlacing)
1. **Dual-Deletion & Summation by Parts:** For a permutation $\pi \in S_r$ with $\pi(1) = i + 1$ and stable descent set $D(\pi) \ni 1$, deleting the prefix value $i+1$ shifts $\{i+2, \dots, r\}$ down by $1$ and yields a bijection onto permutations $\sigma \in S_{r-1}$ with $\sigma(1) \in \{1, \dots, i\}$ and stable descent set $D(\sigma) \not\ni 1$, reducing $|D|$ by $1$. Hence $f_i(z) = z \sum_{j=0}^{i-1} g_j^{(r-2)}(z)$. Substituting into $\Gamma_{\mathsf{U}_{r-1,h}}(z) = \sum_{j=0}^{r-2}\binom{h-2-j}{r-2-j} g_j^{(r-2)}(z)$ (`2611.40956v1` Prop. 4.3) and summing by parts via Pascal's identity gives $z\,\Gamma_{\mathsf{U}_{r-1,h}}(z) = \sum_{i=1}^{r-1}\binom{h-1-i}{r-1-i} f_i(z)$.
2. **All-Rank Positive Expansion:** Applying valuativity of $\Gamma$ to the hyperplane stressings of $M \oplus \mathsf{U}_{1,1}$ yields
   $$\Gamma_{M \oplus \mathsf{U}_{1,1}}(z) = \Gamma_{\mathsf{U}_{r,n} \oplus \mathsf{U}_{1,1}}(z) - \sum_{H \in \mathcal{H}(M)}\!\Big(\Gamma_{\mathsf{U}_{r,|H|}\oplus\mathsf{U}_{1,1}}(z) - z\,\Gamma_{\mathsf{U}_{r-1,|H|}}(z)\Big),$$
   and telescoping $V_i + \sum_H \binom{|H|-1-i}{r-1-i} = V_{i-1} + \binom{n-1-i}{r-1-i}$ eliminates the negative sum completely.
3. **Unconditional $S/W$ & Sparse-Paving $W/D$:** Dividing by $\binom{n}{r-1}$ gives $v_j = \Phi_j - \phi_j$, $w_j = \Phi_j + \sum_{k<j}\phi_k$, $s_j = \sum_{k \le j}(\Phi_k - \phi_k)$, $d_j = \Phi_j + \sum_{i>j}(\Phi_i - \phi_i)$. Our exact polynomial identity `coloop_paving_sw_term_identity` proves $s_{j+1} w_j \ge s_j w_{j+1}$ for all paving $M$ (`coloop_paving_sw_monotonicity_all_j`), while for sparse paving $M$, $\phi_i(r) = 1/r \implies \Phi_i \equiv C \implies w_{j+1} d_j \ge w_j d_{j+1}$ (`sparse_paving_wd_monotonicity_all_j`).

### Proof of Theorem 4B (Corank-2 Nullity-1 Co-Paving Formula)
In $\Lambda_{r,n; r-2, r-1}$ (stressed flat $F_0$ of rank $r-2$ and size $r-1$, with $m = n - r + 1$ elements outside $F_0$), flats of rank $\le r-3$ coincide with $\mathsf{U}_{r,n}$, rank-$(r-2)$ changes occur only inside $F_0$ (independent of $m$), and rank-$(r-1)$ changes involve at most one element $x \notin F_0$ (affine-linear in $m$). Thus $\Delta \mathrm{H}^*(x) = m P_r(x) + Q_r(x)$ is exact affine-linear in $m$. At $m = 0$, $\mathrm{H}^*_{\text{U}|_{m=0}} = 0$ while $\Lambda|_{m=0}$ has no rank-$(r-1)$ flats and a unique rank-$(r-2)$ flat $F_0$ above $\mathcal{L}(\mathsf{U}_{r-2,r-1})$, giving $Q_r(x) = x\,\mathrm{H}^*_{\mathsf{U}_{r-2,r-1}}(x)$. At $m = 1$, $\mathsf{U}_{r,r} = \mathsf{B}_r$ gives $A_r(x)$ while $\Lambda|_{m=1}$ has a unique rank-$(r-1)$ flat above all lower flats, giving $P_r(x) + Q_r(x) = A_r(x)$. Linear interpolation (`corank2_nullity1_copaving_affine_interp`) concludes the proof.

---

## Reproducible Verification

- **Python zero-float exact verifier:** [`src/verify_dual_chow_extensions.py`](src/verify_dual_chow_extensions.py)
  - Command: `python -W error contributions/2026-12-01_dual-chow-truncation-coloop-paving-and-rank4-barriers/src/verify_dual_chow_extensions.py`
  - Result: `AST_AUDIT: 0/0/0 PASS`, 5/5 verification modules PASS, `SHA256-16: 73f090d5b2e4662c`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 zero-dependency kernel:** [`lean/DualChowExtensions.lean`](lean/DualChowExtensions.lean)
  - Command: `lean -DwarningAsError=true contributions/2026-12-01_dual-chow-truncation-coloop-paving-and-rank4-barriers/lean/DualChowExtensions.lean`
  - Result: `EXIT=0` in `2.45s`, 10/10 headline theorems proved, `0 sorry`, `0 warnings`, **`0 Classical.choice`** (`non_diamond_rigidity_rank4_paving_cert` 0 axioms; `truncation_augmentation_term_identity` `[propext]`-only; all others `[propext, Quot.sound]`).
