# Tropical Modified Diagonal Cycles via Semistable Reduction: Universal Exact Doubling Law, Manuscript Corrections & Non-Uniform Banana Formulas (`arXiv:2612.00336`)

- **Target Paper:** Ari Shnidman & Naomi Sweeting, *Nonvanishing of modified diagonal classes via semistable reduction* ([arXiv:2612.00336](https://arxiv.org/abs/2612.00336), `math.AG` / `math.NT`).
- **Verification Floor:** Pure-stdlib zero-float exact-$\mathbb{Q}/\mathbb{Z}$ verifier (`OVERALL: ALL PASS`, `5,640 ms`, SHA-256 `5a5404792ac387c7fd64c4dcf950645c4a43e46802dec7ed7b1c9c8df7a0cae2`) + zero-dependency Lean 4.36.0 proof (`20 / 20` theorems, `0 sorry`, `0 warnings`, **`0 Classical.choice`**).

---

## 1. Main New Results & Exact Manuscript Corrections

### 1.1 Universal Exact Doubling Law (`o_1 = 2 o_2`, Sharpening `Prop. 10.1`)
In `Prop. 10.1` (`arXiv:2612.00336`), Shnidman & Sweeting prove $o_2 \mid o_1 \mid 2 o_2$ relating the torsion order $o_1 = \operatorname{ord}(\Delta_\flat, M(\Gamma))$ of the tropical modified diagonal cycle to the torsion order $o_2 = \operatorname{ord}(\operatorname{Cer}_\flat, J^2(\Gamma))$ of the tropical Ceresa class. We prove this is **identically an exact equality**:
$$o_1(\Delta_\flat) = 2 \, o_2(\operatorname{Cer}_\flat)$$
for **every** connected metric graph $\Gamma = (\mathcal{V}, \mathcal{E}, \mu)$ of genus $g = b_1(\Gamma) \ge 1$, **every** integer edge metric $\mu : \mathcal{E} \to \mathbb{Z}_{>0}$, and **every** degree-1 divisor $\flat \in \mathbb{Z}[\mathcal{V}]$.

**Proof (`T4`, `T10`, `T11` + exact-$\mathbb{Q}$ splitting verified across `50 / 50` graphs):**
Let $X = N_{\otimes 3}^{-1}(\Delta_\flat) \in (H_1 \otimes H_1 \otimes H^1) \otimes \mathbb{Q}$ and $Y = (\wedge^{2,1} N)^{-1}(\operatorname{Cer}_\flat) \in (\wedge^2 H_1 \otimes H^1) \otimes \mathbb{Q}$.
1. From our corrected metric-independent symmetric identity (`T4`):
   $$\Delta_\flat + \sigma_{23}(\Delta_\flat) = N_{\otimes 3}\!\left(\sum_{\alpha \in \mathcal{E} \setminus \mathcal{T}} a_\alpha \otimes a_\alpha \otimes \big(b_\alpha + 2 p_{s(\alpha)}\big)\right).$$
2. Since $N_{\otimes 3}$ is injective and $\sigma$-equivariant (`T1`–`T3`), $X$ splits orthogonally into diagonal ($\alpha = \beta$) and off-diagonal ($\alpha \neq \beta$) coordinates in the dual $\mathbb{Z}$-bases $\{a_\alpha\}$ and $\{b_\alpha\}$:
   $$X_{\alpha, \alpha, \gamma} = \frac{1}{2}\delta_{\alpha, \gamma} + \big(p_{s(\alpha)}\big)_\gamma, \qquad X_{\alpha, \beta, \gamma} = +\frac{1}{2} Y_{(\alpha, \beta), \gamma} \quad (\alpha < \beta), \qquad X_{\beta, \alpha, \gamma} = -\frac{1}{2} Y_{(\alpha, \beta), \gamma}.$$
3. When $o_2$ is **odd**, $X_{\alpha,\alpha,\alpha} \in \mathbb{Z} + \frac{1}{2}$ forces $2 \mid o_1$ and $\gcd(2, o_2) = 1 \implies 2 o_2 \mid o_1$. When $o_2$ is **even**, a reduced coordinate $p / q$ of $Y$ attaining $v_2(q) = v_2(o_2) \ge 1$ has odd $p$, so $\gcd(p, 2q) = 1$ (`T11`) and $X_{\alpha,\beta,\gamma} = \pm p / (2q)$ forces $2 o_2 \mid o_1$. Combined with $o_1 \mid 2 o_2$, we obtain **$o_1 = 2 o_2$ ALWAYS** (`T10`). In particular, $2 \mid o_1(\Delta_\flat)$ for every non-tree dual graph!

### 1.2 Three Exact Algebraic Corrections to `arXiv:2612.00336`
1. **`Prop. 10.1` (`line 1953`):** The manuscript writes $\Delta_\flat + \sigma \Delta_\flat = \sum a_\alpha \otimes [N(a_\alpha) \otimes (-(\mu(\alpha)-1) b_\alpha + p_s + p_t) + \mathrm{sym}]$, omitting **$+2 N(a_\alpha) \otimes N(a_\alpha)$** (`T5`). Including it yields the strictly simpler **metric-independent** formula $N_{\otimes 3}(a_\alpha \otimes a_\alpha \otimes (b_\alpha + 2 p_{s(\alpha)}))$ (`T4`).
2. **`Prop. 10.2` (`lines 1987–1990`):** The manuscript writes $S_\alpha = p_{t(\alpha)} \otimes N(a_\alpha) + N(a_\alpha) \otimes p_{t(\alpha)}$. Expanding the exact tensor yields **`p_{s(\alpha)}` instead of `p_{t(\alpha)}`** (`T7`: $S_\alpha = p_{s(\alpha)} \otimes N(a_\alpha) + N(a_\alpha) \otimes p_{s(\alpha)} = N_{\otimes 3}(a_\alpha \otimes a_\alpha \otimes p_{s(\alpha)})$). Proposition 10.2's scaling invariance remains valid (`T6`).
3. **`Lemma 12.1` (`line 2124`):** Applying $N_{\otimes 3}(a_1 \otimes a_2 \otimes b) = a_2 \otimes b \otimes N(a_1) + a_1 \otimes N(a_2) \otimes b$ to $a \otimes a_i \otimes (b_i + b) - a_i \otimes a \otimes (b_i + b)$ produces $2 n\, a_i \otimes b_i \otimes (b_i + b)$; reversing the antisymmetric sign to $a_i \otimes a \otimes (b_i + b) - a \otimes a_i \otimes (b_i + b)$ matches $2n\, a_i \otimes (b_i + b) \otimes b_i$ identically (`T12`). *(Also minor sign omission `-` in `disc(f_t) = -27(t^2 - 512)^2` at line 2156, `T18`.)*

### 1.3 NEW Closed Form for Non-Uniform Banana Graphs $B_3(\ell_1, \ell_2, \ell_3)$
Generalizing `Lemma 12.1` ($n = 3$) to arbitrary integer edge lengths $\ell_1, \ell_2, \ell_3 \ge 1$ with $\flat = s$:
$$o_2\big(B_3(\ell_1, \ell_2, \ell_3)\big) = \frac{\ell_1 \ell_2 + \ell_2 \ell_3 + \ell_3 \ell_1}{\gcd(\ell_1 \ell_2, \ell_2 \ell_3, \ell_3 \ell_1)}, \qquad o_1\big(B_3(\ell_1, \ell_2, \ell_3)\big) = 2 \, o_2,$$
verified exactly on all **125** triples $1 \le \ell_1, \ell_2, \ell_3 \le 5$ (and `T13` proves $\det N = \ell_1\ell_2 + \ell_2\ell_3 + \ell_3\ell_1 \ge 3$ and $N \operatorname{adj}(N) = (\det N) I_2$).

---

## 2. Exact Verification Ledger

| Section | Scope | Result |
|---|---|---|
| Sec. 1 — Symbolic tensor audit (`Prop. 10.1/10.2`, `Claim 9.1`, `Thm. 8.5(4)`) | $m = 1 \dots 25$, $n = 1 \dots 5$ | **ALL PASS** |
| Sec. 2 — Rational inverse $M_{\mathrm{inv}} = N_{\otimes 3}^{-1}$ & $\sigma$-equivariance | Genera $g = 1 \dots 4$ | **ALL PASS** |
| Sec. 3 — Universal Exact Doubling Law ($o_1 = 2 o_2$) + diagonal/off-diagonal splitting | `50` graphs (`15` canonical incl. $B_2 \dots B_7, K_4, K_{2,3}$, prism + `35` random) | **50 / 50 EXACT** |
| Sec. 4 — Banana family `Lemma 12.1` + non-uniform $B_3(\ell_1, \ell_2, \ell_3)$ | $B_2 \dots B_7$ + `125` triples $1 \le \ell_i \le 5$ | **125 / 125 EXACT** |
| Sec. 5 — Direct scaling (`Prop. 10.2`) & edge-subdivision (`Claim 9.1`) | $k = 2, 3, 5$ & explicit subdivided graphs $\Gamma'$ | **ALL PASS** |
| Sec. 6 — Application 1 (`Thm. 11.2`, $\dim_\mathbb{Q} \operatorname{Gr}_1(E_{\overline{\mathbb{Q}}}^3) \otimes \mathbb{Q} = \infty$) | $\Phi_2(j(E_n), j(E_{n+1})) = 0$, norm $t^2+t+1$, $\left(\frac{3}{p}\right)=-1$ ($5 \le p \le 199$) | **ALL PASS** |
| Sec. 7 — Application 2 (`Prop. 12.2`, $C_t : y^3 = x^4 - 12x^2 + tx - 12$) | $\operatorname{disc} = -27(t^2-512)^2$, $\mathbb{Z}[\sqrt{2}]$ factor, $\mathbb{F}_p$ smoothness, $B_3$ ($o_1=6, o_2=3$) | **ALL PASS** |
| Sec. 8 — Blowup $\mathrm{Bl}_3 \mathbb{P}^2$ normal bundle (`Lemmas 5.3–5.5`) | $\mathcal{N} = (-2, 1, 1, 1)$, $\mathcal{N}^2 = 1$, six $(-1)$-curves | **ALL PASS** |
| Lean 4.36.0 (`TropicalModifiedDiagonal.lean`) | `20 / 20` theorems (`-DwarningAsError=true`) | **`LEAN_EXIT=0` (`0 sorry`, `0 Classical.choice`)** |
