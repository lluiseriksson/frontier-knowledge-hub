# Bounded-Depth Linear Circuit Lower Bounds Beyond Abelian Character Tables: Real Trigonometric Transforms, Non-Abelian Monomial-Induction Fourier Transforms, and Simultaneous Low-Rank + Sparse Rigidity

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**Date:** 2026-11-29  
**Origin:** Direct mathematical extension built upon [ObuchiYuki/fourier-bounded-depth](https://github.com/ObuchiYuki/fourier-bounded-depth) (Yuki Obuchi & meteosimaji, 2026-11-29) and OpenAI's spectral rectangle-price theorem (`github.com/openai/math`, 2026-11-24).  
**Status:** Verified frontier research note & machine-checked structural core (Lean 4.36.0 + zero-float GF($P$) verifier), prepared as a reusable frontier building block for the Eriksson 3-node lab (`pc-principal`, `MSI`, `lenovo-ym`).

---

## Executive Summary

Obuchi (2026-11-29) and meteosimaji (PR #1) proved that every layered depth-$d$ linear circuit $F_G = L_d \cdots L_1$ for the character table of a finite abelian group $G$ of order $N$ requires
$$
\left(\prod_{s=1}^d S_s\right)^{1/d} \ge N^{e(1/d)}, \qquad S = \sum_{s=1}^d S_s \ge d\,N^{e(1/d)}, \qquad e(1/d) = \frac{1 + \sqrt{1 + (d-1)^2}}{d} = 1 + \frac{1}{2d(d-1)} - O(d^{-4}),
$$
with depth-2 bound $S \ge 2 N^{(1+\sqrt{2})/2} = 2 N^{1.2071\dots}$, by combining OpenAI's spectral rectangle price $P_{F_G}(L,W) = (L + \sqrt{L^2+W^2})\log N$ with a support–rank inequality (Theorem S+), dyadic degree-class grouping (Lemma G), and layerwise Kronecker powering.

In their **Scope** section, Obuchi explicitly states: *"The only explicit matrices known to us for which the method gives a nontrivial bound are character tables and matrices built from a few of them by products."*

We break out of that restriction in **four orthogonal directions**, all backed by exact finite-field GF($P$) certificates ([`src/verify_extensions.py`](src/verify_extensions.py)) and a zero-dependency Lean 4.36.0 kernel ([`lean/FourierExtensions.lean`](lean/FourierExtensions.lean), 0 `sorry`, 0 warnings, 0 `Classical.choice`):

| # | Contribution | Main Quantitative Bound | Spectral Input Required |
|---|---|---|---|
| **1** | **Real Trigonometric Transforms** ($\mathrm{DHT}_N$, $\mathrm{DCT\text{-}I/II/III/IV}_N$, $\mathrm{DST\text{-}I/II/III/IV}_N$ over $\mathbb{R}$ or $\mathbb{C}$) | Log-free $S \ge \frac{d}{2} N^{e(1/d)}$ ($\mathrm{DHT}_N$) and $S \ge \frac{d}{8}(2N)^{e(1/d)}$ ($\mathrm{DCT/DST\text{-}II/III/IV}_N$); depth 2: $\Omega(N^{1.2071})$ | **Only `DLin.splus` + `DLin.LCirc.lemmaG`** (zero new axioms!) |
| **2** | **Non-Abelian Finite Fourier Transforms** ($\mathcal{F}_G$ for $D_{2m}$, $\mathrm{Aff}(\mathbb{F}_q)$, Heisenberg $H_{p^3}$, and **all** extraspecial $E_{p^{1+2m}}$) | Block-Diagonal Monomial-Induction Theorem: $D_{2m} \to \Omega(N^{e(1/d)})$; $H_{p^3} \to \Omega(N^{(1+2e(1/d))/3})$ (depth 2: $N^{1.1381}$, turning trivial $N^{0.8047}$ superlinear!); $E_{p^{1+2m}} \to \Omega(N^{\frac{m+(m+1)e(1/d)}{2m+1}}) > N^{1+\frac{1}{2}(e(1/d)-1)}$ for **all** $m \ge 1$ | Direct-sum additivity & Kronecker multiplicativity of OpenAI's spectral point $\varphi$ |
| **3** | **Simultaneous Low-Rank + Sparse Rigidity** ($F_G = C_d + L + W$) | Depth 2 exact Pareto law: $\sqrt{S_1 S_2} + N\sqrt{r} + \sqrt{N E} \ge N^{(1+\sqrt{2})/2}$ (tolerates $r \ll N^{0.4142}$ and $E \ll N^{1.4142}$ **simultaneously**!). Depth $d$: rank up to $N^{(\sqrt{1+(d-1)^2}-1)/(d-1)}$ (**golden ratio conjugate $\phi^{-1}=0.6180$ at $d=3$!**) and sparse errors/skip-wires up to $N^{1 + d(e(1/d)-1)} \approx N^{1 + 1/(2(d-1))}$ | **Only `DLin.splus` + `DLin.LCirc.lemmaG`** |
| **4** | **Universal Spectral-to-Depth-$d$ Principle & Analytic 2-Witness LP Ceiling Proof** | For **any** matrix $M$: $(\prod_{s=1}^d S_s)^{1/d} \ge V_{s_d, c_d}(M)$. Plus an exact, solver-free **2-witness secant polynomial proof** that degree-class grouping + `splus` cannot beat $e(1/d)$ even under full box & effective-degree constraints | Kronecker multiplicativity of $\varphi$ (universal bound); pure algebra (LP barrier) |

---

## 1. Real Trigonometric Transforms: DCT-I/II/III/IV, DST-I/II/III/IV, and DHT

### Theorem 1.1 (Discrete Hartley Transform $\mathrm{DHT}_N$)
Let $(\mathrm{DHT}_N)_{j,k} = \cos(2\pi jk/N) + \sin(2\pi jk/N)$ over $\mathbb{R}$ (or any field $K$ of characteristic $\neq 2$ admitting $\mathbb{Z}/N$ and $i^2=-1$). Then
$$
F_{\mathbb{Z}/N} = \frac{1+i}{2}\,\mathrm{DHT}_N + \frac{1-i}{2}\,P_{\mathrm{rev}}\,\mathrm{DHT}_N,
$$
where $(P_{\mathrm{rev}} x)_j = x_{-j \bmod N}$. Since nonzero scaling and row permutation preserve both $\operatorname{supp}$ and $\operatorname{rank}$, applying `DLin.splus` to any decomposition $\mathrm{DHT}_N = \sum_g M_g$ gives
$$
\sum_g \operatorname{supp}(M_g)^\theta \operatorname{rank}(M_g)^{1-\theta} \ge \frac{1}{2}\,N^{e(\theta)} \qquad (0 < \theta < 1).
$$
Taking $p$-th Kronecker powers (for which $F_{(\mathbb{Z}/N)^p}$ expands into $2^p$ monomial-equivalent copies of $\mathrm{DHT}_N^{\otimes p}$) and $p$-th roots yields the **log-free** layered depth-$d$ wire lower bound
$$
\left(\prod_{s=1}^d S_s\right)^{1/d} \ge \frac{1}{2}\,N^{e(1/d)}, \qquad S \ge \frac{d}{2}\,N^{e(1/d)} \qquad (\text{depth 2: } S \ge N^{(1+\sqrt{2})/2}).
$$

### Theorem 1.2 (DCT-IV, DST-IV, DCT-II, DST-II, DCT-III, DST-III, and DCT-I)
Let $\zeta = e^{i\pi/N}$ be a primitive $2N$-th root of unity and $(E_N)_{j,k} = \zeta^{jk}$ ($0 \le j, k < N$).
1. **Exact Monomial Equivalences**:
   - $\mathrm{DST\text{-}IV}_N = D_{\pm}\,\mathrm{DCT\text{-}IV}_N\,J_N$, where $D_{\pm} = \operatorname{diag}((-1)^j)$ and $J_N$ reverses columns ($k \mapsto N - 1 - k$), via the exact angle identity $(2j+1)(2(N-1-k)+1) + (2j+1)(2k+1) = 4Nj + 2N$.
   - $\mathrm{DST\text{-}II}_N = J_N\,\mathrm{DCT\text{-}II}_N\,D_{\pm}$, via $2(N-1-j)(2k+1) + 2(j+1)(2k+1) = 4Nk + 2N$.
2. **Exact Phase Factorizations**:
   - $D_1^{-1}(\mathrm{DCT\text{-}IV}_N + i\,\mathrm{DST\text{-}IV}_N)D_2^{-1} = E_N$, where $(D_1)_{jj} = e^{i\pi(2j+1)/(4N)}$, $(D_2)_{kk} = e^{i\pi k/(2N)}$.
   - $\operatorname{diag}(e^{-i\pi j/(2N)})\,(\mathrm{DCT\text{-}II}_N + i\,P_{\mathrm{down}}\,\mathrm{DST\text{-}II}_N) = E_N$, where $(P_{\mathrm{down}})_{r, r-1} = 1$ ($1 \le r < N$) is a partial permutation (non-increasing on $\operatorname{supp}$ and $\operatorname{rank}$!).
3. **4-Quadrant $F_{\mathbb{Z}/(2N)}$ Decomposition**:
   From $(aN+j)(bN+k) = jk + N(ak + bj + abN)$ and $\zeta^N = -1$, all four $N \times N$ quadrants of $F_{\mathbb{Z}/(2N)}$ are diagonally equivalent to $E_N$. Hence **$F_{\mathbb{Z}/(2N)}$ is an exact sum of 8 quadrant-monomial (or partial-monomial) copies of $T$** for every $T \in \{\mathrm{DCT\text{-}IV}_N, \mathrm{DST\text{-}IV}_N, \mathrm{DCT\text{-}II}_N, \mathrm{DST\text{-}II}_N\}$.
4. **Consequence**: By `DLin.splus` + Lemma G + Kronecker powering (and transposition for $\mathrm{DCT\text{-}III}_N = \mathrm{DCT\text{-}II}_N^{\mathsf T}$, $\mathrm{DST\text{-}III}_N = \mathrm{DST\text{-}II}_N^{\mathsf T}$), every layered depth-$d$ linear circuit over $\mathbb{R}$ or $\mathbb{C}$ for any of these six transforms satisfies
   $$
   \left(\prod_{s=1}^d S_s\right)^{1/d} \ge \frac{1}{8}\,(2N)^{e(1/d)}, \qquad S \ge \frac{d}{8}\,(2N)^{e(1/d)}.
   $$
   Furthermore, $\mathrm{DCT\text{-}I}_{2N+1}$ restricted to odd rows and odd columns contains $\mathrm{DCT\text{-}IV}_{N/2}$ as an exact submatrix (for even $N$), inheriting the same exponent $N^{e(1/d)}$ up to a constant factor.

*Verified:* `CERT-01`, `CERT-02`, `CERT-03` (exact finite-field GF($P$), 0 floats) and Lean 4.36.0 (`dht_linear_combination_identity`, `dct4_reversal_angle_sum`, `dct2_reversal_angle_sum`, `f2n_quadrant_exponent`, `dct4_to_E_exponent`).

---

## 2. Non-Abelian Finite Fourier Transforms: Block-Diagonal Monomial-Induction Theorem

For a non-abelian finite group $G$ of order $N$, a naive single-subgroup restriction to an abelian subgroup $A \le G$ yields only $|A|^{e(1/d)}$, which is **trivial ($< N$)** whenever $|A| < N^{1/e(1/d)}$ (e.g., for the Heisenberg group $H_{p^3}$, $|A| = p^2 = N^{2/3}$ gives $N^{0.8047} < N$ at depth 2!).

### Theorem 2.1 (Block-Diagonal Monomial-Induction Theorem)
Let $G = A \rtimes H$ (or more generally, let $A \trianglelefteq G$ be an abelian normal subgroup of index $k = |G/A|$ whose free-orbit irreps are monomial-induced $\rho = \operatorname{Ind}_A^G(\chi)$). Let $\widehat{A}_{\mathrm{free}} = \{\chi \in \widehat{A} : \operatorname{Stab}_{G/A}(\chi) = \{1\}\}$ and $\widehat{A}_{\mathrm{nf}} = \widehat{A} \setminus \widehat{A}_{\mathrm{free}}$.
In the canonical $A$-adapted induced basis of each free-orbit irrep:
1. Every matrix entry $(\rho(h_0 a))_{h_1, h_2} = \mathbf{1}_{h_1 = h_0 h_2}\,(h_2^{-1}\cdot\chi)(a)$ vanishes identically on all cosets except $h_0 = h_1 h_2^{-1}$.
2. Grouping the $k\,|\widehat{A}_{\mathrm{free}}|$ free-orbit rows by coset block $h_0 = h_1 h_2^{-1}$ and columns by coset $h_0 A$ exhibits an **exact block-diagonal submatrix** of $\mathcal{F}_G$ with **identically zero** off-diagonal blocks:
   $$
   \mathcal{F}_G\big|_{\text{free-orbit rows}} = \bigoplus_{h_0 \in G/A} (F_A)\big|_{\widehat{A}_{\mathrm{free}} \times A} = I_k \otimes (F_A)\big|_{\widehat{A}_{\mathrm{free}} \times A}.
   $$
3. By submatrix restriction monotonicity, direct-sum additivity, and subadditivity of OpenAI's spectral point $V_{s,c}$:
   $$
   V_{s,c}(\mathcal{F}_G) \;\ge\; k\cdot\Bigl(|A|^{e(\theta)} - V_{s,c}\bigl(F_A|_{\widehat{A}_{\mathrm{nf}} \times A}\bigr)\Bigr).
   $$
4. Because $\mathcal{F}_{G^p} = \mathcal{F}_G^{\otimes p}$ and $V_{s_d, c_d}$ is multiplicative on Kronecker powers, every layered depth-$d$ linear circuit for $\mathcal{F}_G$ satisfies $(\prod_{s=1}^d S_s)^{1/d} \ge V_{s_d, c_d}(\mathcal{F}_G)$ (**zero log factors**).

### Corollary 2.2 (Four Benchmark Non-Abelian Families — First Unconditional Superlinear Bounds)
- **Dihedral $D_{2m} = \mathbb{Z}/m \rtimes \mathbb{Z}/2$** ($N = 2m$, $k = 2$, $|\widehat{A}_{\mathrm{nf}}| \le 2$):
  $$V_{s_d, c_d}(\mathcal{F}_{D_{2m}}) \ge 2\bigl(m^{e(1/d)} - 2m^{1/d}\bigr) = \bigl(2^{1-e(1/d)} - o(1)\bigr)\,N^{e(1/d)} \qquad (\text{full abelian exponent!}).$$
- **Affine $\mathrm{Aff}(\mathbb{F}_q) = \mathbb{F}_q \rtimes \mathbb{F}_q^\times$** ($N = q(q-1)$, $k = q-1$, $|\widehat{A}_{\mathrm{nf}}| = 1$):
  $$V_{s_d, c_d}(\mathcal{F}_{\mathrm{Aff}(\mathbb{F}_q)}) \ge (q-1)\bigl(q^{e(1/d)} - q^{1/d}\bigr) = (1-o(1))\,N^{\frac{1+e(1/d)}{2}} \qquad (\text{depth 2: } N^{1.10355\dots}).$$
- **Heisenberg $H_{p^3}$** ($N = p^3$, $A \cong \mathbb{F}_p^2$, $k = p$, $|\widehat{A}_{\mathrm{nf}}| = p$):
  $$V_{s_d, c_d}(\mathcal{F}_{H_{p^3}}) \ge p\bigl(p^{2e(1/d)} - p^{1 + 2/d}\bigr) = (1-o(1))\,N^{\frac{1+2e(1/d)}{3}} \qquad (\text{depth 2: } N^{1.13807\dots} \text{ vs trivial } N^{0.8047}!).$$
- **All Extraspecial $p$-Groups $E_{p^{1+2m}}$** ($N = p^{1+2m}$, arbitrary $m \ge 1$, $A \cong \mathbb{F}_p^{m+1}$, $k = p^m$):
  The naive residual bound $p^m \cdot |A|^{1/d}$ fails for $m \ge 3$ at $d = 2$. Instead, observe that the center-trivial residual **factors exactly as a Kronecker product**:
  $$R = F_A|_{\widehat{A}_{\mathrm{nf}} \times A} = F_{\mathbb{F}_p^m} \otimes \mathbf{1}_{1 \times p} \implies V_{s_d, c_d}(R) \le p^{m\,e(1/d) + 1/d}.$$
  Since $(m+1)e(1/d) - (m e(1/d) + 1/d) = e(1/d) - 1/d = \sqrt{1+(d-1)^2}/d \ge 1/\sqrt{2} > 0$ **independent of $m$**, we obtain for **ALL** $m \ge 1$ and **ALL** $d \ge 2$:
  $$V_{s_d, c_d}(\mathcal{F}_{E_{p^{1+2m}}}) \ge \bigl(1 - p^{-1/\sqrt{2}}\bigr)\,N^{\frac{m + (m+1)e(1/d)}{2m+1}} > \bigl(1 - p^{-1/\sqrt{2}}\bigr)\,N^{1 + \frac{1}{2}(e(1/d)-1)}.$$
  Even as $m \to \infty$, the superlinear excess never vanishes!

*Verified:* `CERT-04`, `CERT-05`, `CERT-06` (exact GF($P$) up to order $3^5 = 243$) and Lean 4.36.0 (`heisenberg_depth2_rational_separation`, `extraspecial_universal_half_excess_floor`, `extraspecial_kronecker_residual_gap`, `heisenberg_schrodinger_cocycle`, `monomial_coset_block_disjoint`).

---

## 3. Simultaneous Low-Rank + Sparse Rigidity & Corruption-Robust Depth-$d$ Circuits

### Theorem 3.1 (Depth-2 Triple-Decomposition Master Inequality)
If $F_G = U V + L + W$ where $U V$ is a layered depth-2 circuit ($S_1 = \operatorname{supp} V, S_2 = \operatorname{supp} U$), $\operatorname{rank}(L) \le r$, and $\operatorname{supp}(W) \le E$, then applying `DLin.splus` at $\theta = 1/2$ yields (with **zero log factors**):
$$
\sqrt{S_1 S_2} + N\sqrt{r} + \sqrt{N E} \;\ge\; N^{(1+\sqrt{2})/2}.
$$
**Striking consequence:** Even if we allow **simultaneously** a low-rank perturbation of rank $r \le \frac{1}{9} N^{\sqrt{2}-1} = \frac{1}{9} N^{0.4142\dots}$ AND $E \le \frac{1}{9} N^{\sqrt{2}} = \frac{1}{9} N^{1.4142\dots}$ arbitrary corrupted entries (or direct input-to-output skip wires — **polynomially more skip wires than the depth-2 wire lower bound $N^{1.2071}$ itself!**), the remaining depth-2 circuit $UV$ STILL requires $S_1 + S_2 \ge \frac{2}{3} N^{(1+\sqrt{2})/2}$ wires.

### Theorem 3.2 (Depth-$d$ Generalized Rigidity Thresholds)
For any depth $d \ge 2$ and decomposition $F_G = L_d \cdots L_1 + L + W$, Proposition D gives
$$
N^{e(1/d)} \le 2 B^{2(d-1)} \left(\prod_{s=1}^d S_s\right)^{1/d} + N^{2/d} r^{(d-1)/d} + E^{1/d} N^{(d-1)/d},
$$
tolerating simultaneously:
- **Rank threshold**: $r \ll N^{\rho(d)}$, where $\rho(d) = \frac{\sqrt{1+(d-1)^2} - 1}{d-1}$ solves $(d-1)\rho^2 + 2\rho - (d-1) = 0$.
  - $d=2$: $\rho(2) = \sqrt{2}-1 \approx 0.4142$.
  - $d=3$: $\rho(3) = \frac{\sqrt{5}-1}{2} = \phi^{-1} \approx 0.6180$ (**exact golden ratio conjugate!**).
  - $d=4$: $0.7208$; $d=5$: $0.7808$; $d \to \infty$: $1 - \frac{1}{d-1} + O(d^{-2})$.
- **Sparse/skip-wire threshold**: $E \ll N^{\sigma(d)}$, where $\sigma(d) = 1 + d(e(1/d) - 1) = 2 - d + \sqrt{1+(d-1)^2} = 1 + \frac{1}{2(d-1)} - O(d^{-3})$ — **exact factor-$d$ amplification** of the circuit wire excess exponent!

---

## 4. Universal Spectral-to-Depth-$d$ Theorem & Exact 2-Witness Secant Proof of the Degree-Class Barrier

### Theorem 4.1 (Universal Spectral-to-Depth-$d$ Principle)
For **every** matrix $M \in K^{R \times C}$ and **every** layered depth-$d$ linear circuit $M = L_d \cdots L_1$ with layer wire counts $S_1, \dots, S_d$, Kronecker powering $M^{\otimes p} = L_d^{\otimes p} \cdots L_1^{\otimes p}$ together with Lemma G and Kronecker multiplicativity $V_{s_d, c_d}(M^{\otimes p}) = V_{s_d, c_d}(M)^p$ gives the log-free bound
$$
V_{s_d, c_d}(M) \;\le\; \left(\prod_{s=1}^d S_s\right)^{1/d} \;\le\; \frac{S}{d}, \qquad s_d = \frac{1}{\sqrt{1+(d-1)^2}},\quad c_d = \frac{d-1}{\sqrt{1+(d-1)^2}}.
$$

### Theorem 4.2 (Exact 2-Witness Secant Barrier for Dyadic Degree-Class Proofs)
In Obuchi's Remark 5, an unspecified LP computation is cited to claim that Theorem S+ with degree classes cannot beat $e(1/d)$. We give a **100% analytic, solver-free, Lean-verified proof** that even when adding all box constraints ($\operatorname{supp}(M_g) \le N^2$, $\operatorname{rank}(M_g) \le N$), effective-degree constraints ($\deg_{\text{eff}} \le c_{t \pm 1}$), and all $d-1$ intermediate-layer pivot bounds, **two explicit primal witnesses** block any improvement over $\alpha = e(1/d) - 1$ for **all** $\theta \in (0, 1)$:
- **Witness $W_1$** (high-rank regime, $x_t = 1, a_t = b_t = \alpha \implies r = 1, p = 1 + d\alpha$):
  $$W_1(\theta) = 1 + d\alpha\,\theta \quad\text{satisfies}\quad (W_1(\theta)-\theta)^2 - (1-2\theta+2\theta^2) = 2d\alpha\,\theta(1-d\theta) \ge 0 \quad \forall\,\theta \in [0, 1/d].$$
- **Witness $W_2$** (full-support regime, $a_t = b_t = \beta = \frac{1-\alpha}{d-1}, x_t = 1 + \alpha - \beta \implies p = 2, r = 1 - \frac{1-d\alpha}{d-1}$):
  $$W_2(\theta) = 2\theta + (1-\theta)(1-k) \quad (k = \tfrac{d-r}{d-1})\quad\text{satisfies}\quad (W_2(\theta)-\theta)^2 - (1-2\theta+2\theta^2) = (2 - k^2)(1-\theta)(\theta - 1/d) \ge 0 \quad \forall\,\theta \in [1/d, 1].$$
Geometrically, $W_1$ and $W_2$ are the **exact secant lines** of the strictly convex curve $e(\theta)$ on $[0, 1/d]$ and $[1/d, 1]$ meeting at the unique kink $\theta = 1/d$.

**Strategic Research Lesson for `PC-man` and `MSI`:** To break the $1 + \Theta(1/d^2)$ barrier toward the upper bound $1 + \Theta(1/d)$, **no refinement of dyadic degree-class grouping or choice of $\theta$ can ever succeed**. A genuinely stronger bound MUST either: (i) go beyond binary $(\operatorname{supp}, \operatorname{rank})$ evaluation to a **higher-dimensional spectral placement** (multi-rectangle / $d$-partite tensor spectral price directly tracking intermediate layers), OR (ii) exploit **graph-expansion / spectral-norm / incidence-geometry** correlations between adjacent layers of $L_d \cdots L_1$ that Lemma G erases.
