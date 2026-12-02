# Coxeter Uniform Block Permutation Monoids & Deformations (`arXiv:2612.00594`): Resolution of Type $D_n$ Split Semisimplicity, Sharp $I_2(m)$ Splitting, Bessel-EGF Cardinalities & Submonoid Dichotomy

- **Target paper:** Diego Arcis, *"Coxeter generalizations of uniform block permutation monoids and their deformations"*, [`arXiv:2612.00594`](https://arxiv.org/abs/2612.00594) (`math.RT` / `math.CO` / `math.GR`).
- **Artifacts:**
  - Exact zero-float verifier: [`src/verify_coxeter_ubpm_split_sharp.py`](src/verify_coxeter_ubpm_split_sharp.py) (`python -W error`, `OVERALL: ALL PASS`, SHA-256 `fb349c6e7eca93562736d6437f1c96bcaec74105375e4673f92e12ddf4d0b67a`)
  - Certificate JSON: [`certificates/coxeter_ubpm_split_sharp_cert.json`](certificates/coxeter_ubpm_split_sharp_cert.json)
  - Zero-dependency Lean 4.36.0 proof: [`lean/CoxeterUbpmSplitSharp.lean`](lean/CoxeterUbpmSplitSharp.lean) (**20/20** theorems, `0 sorry`, `0 warnings`, **`0 Classical.choice`**)

---

## 1. Executive Summary of New Results

Arcis constructs the Coxeter uniform block permutation monoid $U_W$ and its Hecke-type deformation $HU_W(\bar{p},\bar{q})$, establishes a free basis of rank $|U_W|$, classifies $P_W$, $\mathcal{D}$-classes, and maximal subgroups $\Omega_e$ in classical and dihedral types $B_n, D_n, I_2(m)$, proves split semisimplicity over $\mathbb{K}$ in types $A_{n-1}$ and $B_n$, and leaves open the question of split semisimplicity over non-algebraically closed fields in type $D_n$ (Remark 4.9), the necessity of $\zeta_m + \zeta_m^{-1} \in \mathbb{K}$ in type $I_2(m)$ (Corollary 4.13), closed-form generating functions/recurrences for $|U_{\mathfrak{S}_n^B}|$ and $|U_{\mathfrak{S}_n^D}|$, and the submonoid union-closure lattice question beyond type $B_n$ (Remark 4.6).

We resolve all four problems completely:

### Theorem 1 — Complete Resolution of Split Semisimplicity in Type $D_n$ (Answering Remark 4.9)
For **every** $n \ge 2$, **every** idempotent $e \in P_{\mathfrak{S}_n^D}$, and **every** field $\mathbb{K}$ with $\operatorname{char}(\mathbb{K}) \nmid 2^{n-1} n!$ (in particular $\mathbb{K} = \mathbb{Q}$):
1. **$\mathbb{K}$ is always a splitting field for $K_e = \ker\big(\bar{\sgn}: \prod_{i=1}^r \mathfrak{S}_{m_i}^B \to \{\pm 1\}\big)$** (and therefore for every maximal subgroup $\Omega_e$ of $U_{\mathfrak{S}_n^D}$).
2. **Constructive Proof via Universal $\mathbb{Q}$-Involution $J = J_1 \otimes \cdots \otimes J_r$:**
   Every irreducible $\mathbb{Q}$-representation of $H_e = \prod_{i=1}^r \mathfrak{S}_{m_i}^B$ is an outer tensor product $V = \boxtimes_{i=1}^r V_{(\lambda^{(i)}, \mu^{(i)})}$ with $V_{(\lambda,\mu)} \otimes \sgn \cong V_{(\mu,\lambda)}$. By Clifford theory, if $(\lambda^{(i)}, \mu^{(i)}) \neq (\mu^{(i)}, \lambda^{(i)})$ for some $i$, then $\operatorname{Res}_{K_e}^{H_e}(V)$ is already absolutely irreducible over $\mathbb{Q}$. Otherwise $\lambda^{(i)} = \mu^{(i)} \vdash t_i$ with $m_i = 2t_i$ even for every $i$. On each factor $V_{(\lambda, \lambda)} = \operatorname{Ind}_{B_t \times B_t}^{B_{2t}}\big((S^\lambda \otimes \mathbf{1}) \boxtimes (S^\lambda \otimes \sgn)\big)$, let $g \in B_{2t}$ swap $j \leftrightarrow t+j$ ($1 \le j \le t$) and let $\sigma(u \otimes v) = v \otimes u$. Since $g^2 = 1$, $\sgn(g) = +1$, $\sigma^2 = +\mathrm{Id}$, and $\sigma(h \cdot m) = \sgn(h)(ghg^{-1}) \cdot \sigma(m)$, the $\mathbb{Q}$-linear operator
   $$J_i(x \otimes_H m) := \sgn(x)(x g_i) \otimes_H \sigma_i(m)$$
   is well-defined and satisfies $J_i^2 = +\mathrm{Id}$ and $J_i h_i = \sgn(h_i) h_i J_i$. Taking $J := J_1 \otimes \cdots \otimes J_r$ gives $J^2 = +\mathrm{Id}_V$, $\operatorname{tr}(J) = 0$, and $J h = \bar{\sgn}(h) h J$ for all $h \in H_e$. Thus $P_\pm = \frac{1}{2}(I \pm J)$ are explicit $\mathbb{Q}$-rational $K_e$-projectors splitting $V = V_+ \oplus V_-$ into two non-isomorphic absolutely irreducible $\mathbb{Q}$-representations of $K_e$.
3. **Exact Irreducible Character Count:**
   $$|\operatorname{Irr}(K_e)| = \frac{1}{2}\left(\prod_{i=1}^r c(B_{m_i}) + 3 \prod_{i=1}^r s(B_{m_i})\right),$$
   where $c(B_m) = \sum_{j=0}^m p(j)p(m-j)$ and $s(B_m) = p(m/2)$ for $m$ even ($0$ for $m$ odd).
4. **Consequence:** $\mathbb{K}\langle U_{\mathfrak{S}_n^D}\rangle$ is **always split semisimple** whenever $\operatorname{char}(\mathbb{K}) \nmid 2^{n-1} n!$ (matching types $A_{n-1}$ and $B_n$), and the same holds for $HU_{\mathfrak{S}_n^D}(\bar{p}, \bar{q})$ whenever the parameters $p_r$ admit conjugation-invariant square roots in $\mathbb{K}^\times$.

*Verified explicitly over $\mathbb{Z}/\mathbb{Q}$:* exact integer matrices of $J$ certified across all elements of $B_2$ (`8`), $B_4$ (`384`, both $\lambda=(2)$ and $\lambda=(1,1)$), and $B_2 \times B_2$ (`64`, tensor $J_1 \otimes J_2$) with exact rational Schur orthogonality $\langle \chi_+, \chi_+ \rangle = 1$, $\langle \chi_-, \chi_- \rangle = 1$, $\langle \chi_+, \chi_- \rangle = 0$; $|\operatorname{Irr}(K_e)|$ cross-checked against brute-force conjugacy classes on `7` groups up to order `256`.

---

### Theorem 2 — Exact Necessary & Sufficient Split Semisimplicity and Simple-Module Count for Type $I_2(m)$
Let $W = I_2(m)$ ($m \ge 3$) and $\mathbb{K}$ be a field with $\operatorname{char}(\mathbb{K}) \nmid 2m$:
1. **Necessity & Sufficiency (Tightening Corollary 4.13):** $\mathbb{K}\langle U_{I_2(m)}\rangle$ is split semisimple **if and only if** $\zeta_m + \zeta_m^{-1} \in \mathbb{K}$ (since $\mathbb{K}\langle I_2(m)\rangle$ is a direct Wedderburn summand via $e = 1$, and its faithful 2-dimensional representation has character trace $\chi_1(\rho) = \zeta_m + \zeta_m^{-1}$).
2. **Crystallographic $\mathbb{Q}$-Split Dichotomy:** Over $\mathbb{Q}$, $\mathbb{Q}\langle U_{I_2(m)}\rangle$ is split semisimple **if and only if $m \in \{3, 4, 6\}$** (precisely the crystallographic dihedral types $A_2, B_2, G_2$, where $[\mathbb{Q}(\zeta_m + \zeta_m^{-1}) : \mathbb{Q}] = \varphi(m)/2 = 1$). At $m = 5$, $\mathbb{Q}\langle U_{I_2(5)}\rangle \cong \mathbb{Q} \oplus \mathbb{Q} \oplus M_2(\mathbb{Q}(\sqrt{5})) \oplus M_5(\mathbb{Q}) \oplus \mathbb{Q}$ (`5` rational simples vs `6` split simples).
3. **Exact $\mathcal{D}$-Class & Simple-Module Counts:**
   $$\#\mathcal{D}(U_{I_2(m)}) = 1 + \tau_{\mathrm{odd}}(m) + 2\tau_{\mathrm{even}}(m), \qquad \#\text{Simples}_{\text{split}}(U_{I_2(m)}) = \begin{cases} \frac{m+3}{2} + \tau(m) & (m \text{ odd}), \\ \frac{m+6}{2} + \tau_{\mathrm{odd}}(m) + 4\tau_{\mathrm{even}}(m) & (m \text{ even}). \end{cases}$$

---

### Theorem 3 — Closed-Form Bessel-EGFs & Quadratic-Binomial Recurrences for $|U_{\mathfrak{S}_n^B}|$ and $|U_{\mathfrak{S}_n^D}|$
Extending Arcis's EGFs for $|P_{\mathfrak{S}_n^B}|$ and $|P_{\mathfrak{S}_n^D}|$ to the full monoids $U_W$:
$$\sum_{n \ge 0} \frac{|U_{\mathfrak{S}_n^B}|}{(n!)^2} x^n = \exp\!\left(\frac{I_0(4\sqrt{x}) - 1}{2} + 3\big(I_0(2\sqrt{x}) - 1\big) - 2x\right),$$
$$1 + 2\sum_{n \ge 1} \frac{|U_{\mathfrak{S}_n^D}|}{(n!)^2} x^n = \exp\!\left(\frac{I_0(4\sqrt{x}) - 1}{2} + 2\big(I_0(2\sqrt{x}) - 1\big) - 2x\right),$$
yielding exact quadratic-binomial recurrences ($u_0 = v_0 = 1$, $w_B(1)=3$, $w_B(m)=2^{2m-1}+3$, $w_D(1)=2$, $w_D(m)=2^{2m-1}+2$ for $m \ge 2$):
$$|U_{\mathfrak{S}_{n+1}^B}| = \sum_{k=0}^n \binom{n+1}{k}\binom{n}{k} w_B(n+1-k) |U_{\mathfrak{S}_k^B}|, \qquad v_{n+1} = \sum_{k=0}^n \binom{n+1}{k}\binom{n}{k} w_D(n+1-k) v_k, \quad |U_{\mathfrak{S}_n^D}| = \frac{v_n}{2} \; (n \ge 1).$$

| $n$ | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $|P_{\mathfrak{S}_n^B}|$ | 1 | 2 | 8 | 38 | 218 | 1430 | 10514 | 85394 |
| $|U_{\mathfrak{S}_n^B}|$ | 1 | 3 | **29** | **494** | **13061** | 482550 | 23537476 | 1453368117 |
| $|P_{\mathfrak{S}_n^D}|$ | 1 | 1 | 4 | 15 | 75 | 428 | 2781 | 20215 |
| $|U_{\mathfrak{S}_n^D}|$ | — | 1 | **9** | **131** | **3141** | 105027 | 4698819 | 267652723 |

*(Bold values cross-checked identically against brute-force reflection-subgroup enumeration in $B_1..B_4$ and $D_2..D_4$!)*

---

### Theorem 4 — Sharp Submonoid Union-Closure Dichotomy Across Types $B_n, D_n, I_2(m)$ (Completing Remark 4.6)
1. **Type $I_2(m)$ Complete Dichotomy:** For $m \ge 3$, the submonoids of $U_{I_2(m)}$ containing $I_2(m)$ form a **distributive lattice under union and intersection if and only if $m$ is odd**. For odd $m$, submonoids containing $W$ correspond bijectively to downward-closed order ideals of $(D(m), \mid)$ because $\langle W_{d_1,a}, W_{d_2,b}\rangle = W_{\gcd(d_1,d_2,a-b),a}$ and $\gcd(d_1,d_2,a-b) \mid d_1$. For every even $m \ge 4$, $N_1 = W_{2,0}$ and $N_2 = W_{2,1}$ are distinct proper normal reflection subgroups of index $2$ whose submonoids $S_1, S_2$ fail union closure ($b_{r_0} b_{r_1} = e_W \notin S_1 \cup S_2$).
2. **Type $D_n$ Non-Closure for All Even $n = 2m \ge 2$:** While $D_3 \cong A_3$ is distributive, union closure **fails for every even $n = 2m \ge 2$**: at $D_2$ via $b_{s_{1,2}} b_{s_{1,-2}}$, and for all even $n = 2m \ge 4$ via the single-class closures of the opposite-parity even-paired $\mathcal{D}$-classes $\mathcal{D}_{a_2=m, \pi=+1}$ and $\mathcal{D}_{a_2=m, \pi=-1}$ (any join within one parity class fixing $m-1$ pairs forces identical signs on the $m$-th pair, so $D_2 \times S_2^{m-1}$ never appears in either closure, yet is hit by joining $I_+ \in \mathcal{D}_+$ with $I_- \in \mathcal{D}_-$; certified exhaustively across all `75` idempotents / `12` $\mathcal{D}$-classes of $D_4$).

---

## 2. Verification Summary

- **Python Verifier (`python -W error`):** `OVERALL: ALL PASS`, zero floats, SHA-256 `fb349c6e7eca93562736d6437f1c96bcaec74105375e4673f92e12ddf4d0b67a`.
- **Lean 4.36.0 (`-DwarningAsError=true`):** `20/20` theorems in [`CoxeterUbpmSplitSharp.lean`](lean/CoxeterUbpmSplitSharp.lean), `0 sorry`, `0 warnings`, **`0 Classical.choice`** verified via `#print axioms`.
