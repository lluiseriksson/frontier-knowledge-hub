# Hilbert Series of Jet Schemes of Determinantal Varieties (`arXiv:2611.40141`)

- **Paper:** Yongxin Xu & Huaiqing Zuo, *Hilbert series of jet schemes of determinantal varieties* (`arXiv:2611.40141`, Tsinghua University, `math.AG`, Nov 2026) — proves the Hilbert series assertion of the Chen–Zuo conjecture (`Conjecture 1.2`): $H_{P_k(\mathcal{L}_r^{m,n})}(z) = H_{\mathcal{L}_r^{m,n}}(z)^{k+1}$.
- **Verification Status:** **ALL PASS** — Pure-stdlib zero-float exact algebraic verifier (`OVERALL: ALL PASS`, `157 ms`, SHA-256 `d2a4081a597627625ab236a3102e98f21c758f845bc184336320f484f6301ec8`) + **20 / 20** zero-dependency constructive Lean 4.36.0 theorems (`-DwarningAsError=true`, `1.72 s`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `5` axiom-free `[]`).

---

## Key New Formula, Direct Verification, and Manuscript Errata

### 1. NEW Exact Closed-Form Symmetric-Function Inversion Formula for `Lemma 3.13` (`T1`–`T5`)
In `Step 6` (`Lemma 3.13`, `lines 769–791`), the authors show that the $(k+1) \times (k+1)$ Hankel change-of-basis matrix $M_\eta = \bigl(\eta(t^{l+p})\bigr)_{0 \le l, p \le k}$ (where $\eta(f) = [t^k](f \bmod f_\varepsilon(t))$ and $f_\varepsilon(t) = \prod_{\alpha=0}^k (t - \lambda_\alpha \varepsilon)$) is invertible over $K[\varepsilon]$ by reversing its columns. We identify the exact symmetric-function structure of BOTH $M_\eta$ and $M_\eta^{-1}$ over $\mathbb{Z}[\varepsilon, \lambda_0, \dots, \lambda_k]$:
- $\eta(t^{k + m}) = h_m(\lambda_0, \dots, \lambda_k)\,\varepsilon^m$ (complete homogeneous symmetric polynomial) for $m \ge 0$, and $0$ for $m < 0$;
- $\det(M_\eta) = (-1)^{\binom{k+1}{2}} \in \{\pm 1\}$ (`T5`);
- **Exact closed-form inverse** (`T1`–`T3`, verified for $k = 1, 2, 3, 4$):
  $$(M_\eta^{-1})_{a, l} = (-1)^{k - a - l} e_{k - a - l}(\lambda_0, \dots, \lambda_k)\,\varepsilon^{k - a - l} \quad (a + l \le k,\; 0 \text{ otherwise}),$$
  yielding the explicit inversion formula for `line 790`:
  $$c_{ij}^{(a)}(\varepsilon) = \sum_{l=0}^{k-a} (-1)^{k - a - l} e_{k - a - l}(\lambda_0, \dots, \lambda_k)\,\varepsilon^{k - a - l}\,\theta(w_{ij}^{(l)}).$$

### 2. Direct Coordinate-Ring Verification of the Main Theorem & Conca–Herzog Specializations (`T14`–`T19`)
- Verified Conca–Herzog (`Thm. 1.1`, `Eq. 1`) exactly over $\mathbb{Q}[z]$ for $\mathcal{L}_2^{2,n}$ ($n=2..7$, matching `Thm. 1.3`), $\mathcal{L}_3^{3,n}$ ($n=3..8$, matching `Thm. 1.2`, proved symbolically in `T15`), $\mathcal{L}_3^{4,4}$ ($h$-vector `[1,4,10,4,1]`), and $\mathcal{L}_4^{4,4}$ ($h$-vector `[1,1,1,1]`).
- Directly computed exact symbolic $\mathbb{Q}$-ranks of degree-$d$ monomials in $D_0 = \mathbb{Q}[u_{ij}^{(l)}]$ (NO Gröbner basis heuristic!) and confirmed exact equality with $[z^d] H_{\mathcal{L}_r^{m,n}}(z)^{k+1}$ for:
  - $P_1(\mathcal{L}_2^{2,2})$ (`[1, 8, 34, 104]`, `T16`),
  - $P_2(\mathcal{L}_2^{2,2})$ (`[1, 12, 75]`, `T17`),
  - $P_1(\mathcal{L}_2^{2,3})$ (`[1, 12, 72]`, `T18`),
  plus `Eq. (2)` extra-component degree-3 emergence for $J_1(\mathcal{L}_2^{3,3})$ (`T19`).

### 3. Complete Verification of Steps 2–5 (`T6`–`T13`, `T20`) & Three Manuscript Errata
- Verified `Prop. 3.1` Vandermonde determinant (`T6`–`T7`) & Lagrange interpolation (`T8`), `Lemmas 3.4, 3.6, 3.8` companion matrix & spectral projectors $P_\alpha(D, c)$ (`T9`–`T10`), `Prop. 2.3` matrix trace-product factorization (`T12`–`T13`, `64` $3\times 3$ checks), and `Lemma 3.11` commutative diagram (`T20`).
- **Three Manuscript Errata Catalogued:**
  1. **Springer nilpotent orbit partition missing transpose (`Sec. 2.3`, `line 342`):** States that $J_0$ has Jordan blocks of sizes $b_1, \dots, b_l$; in fact, for $D \in \mathfrak{u}_{F_\bullet}$ ($D F_{i-1} \subset F_i$), the Jordan partition is the **conjugate (transpose) partition $(b_1, \dots, b_l)^{\mathsf{t}}$** (as correctly used in `Step 3`, `line 553`, where $(r-1)^{k+1}$ gives $r-1$ Jordan blocks of size $k+1$; verified explicitly on a $6\times 6$ nilpotent for $b=(2,2,2) \mapsto (3,3)$ and in `T11`).
  2. **Main Theorem wording slip (`line 211`):** Writes *"$(k+1)$th **square**"* instead of *"$(k+1)$th **power**"*.
  3. **Precision slip (`line 573`):** Writes *"$Z_0 \simeq T^* F$ is the nilpotent orbit $\mathcal{N}$"* — $Z_0 \simeq T^* F$ is the **Springer resolution** of $\mathcal{N}$ (its image $\mu(Z_0) = \mathcal{N}$, with $K[Z_0] \simeq K[\mathcal{N}]$ by normality and Zariski's Main Theorem as used in `line 682`); also minor missing `$(z)$` in `Eq. (2)` (`line 175`).

---

## Artifacts
- Verifier: [`src/verify_jet_schemes_determinantal_hilbert.py`](src/verify_jet_schemes_determinantal_hilbert.py)
- Certificate: [`certificates/jet_schemes_determinantal_hilbert_cert.json`](certificates/jet_schemes_determinantal_hilbert_cert.json)
- Lean 4.36.0 proof: [`lean/JetSchemesDeterminantalHilbert.lean`](lean/JetSchemesDeterminantalHilbert.lean)
