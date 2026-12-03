# String Two-Point Function = Height Function on a Curve (`arXiv:2612.00727`)

- **Paper:** Anindya Dey, Gabriel Herczeg, An Huang, Nicolas Jaramillo Torres, Jacob H. Swenberg, *String two-point function $=$ height function on a curve*, `arXiv:2612.00727` (`math-ph` / `math.AG` / `math.NT`).
- **Artifacts:**
  - Zero-float exact verifier: `src/verify_string_two_point_neron_height.py` (`OVERALL: ALL PASS`, `105 ms`, SHA-256 `bc4c4d110e214d8ce5463f3b74f83f678369056da6144562ff35282584a19e99`)
  - Deterministic certificate: `certificates/string_two_point_neron_height_cert.json`
  - Zero-dependency Lean 4.36.0 proof: `lean/StringTwoPointNeronHeight.lean` (`20/20` theorems, `2.16 s`, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `1` axiom-free `[]`)

## Key Verified Results, Closed-Form Extensions & Manuscript Audit

1. **Exact Closed-Form Rational Green's Function for All Tate Curves $I_N$ (`T1–T5`, Check 1):**
   - For the $N$-cycle dual graph $C_N$ with uniform measure $\mu_u \equiv 1/N$ and cyclic distance $d = \min(|i-j|, N - |i-j|)$, we prove universally for ALL $N \ge 1$ in Lean 4.36.0:
     $$g_{\mu_u}(i, j) = \frac{6 d^2 - 6 N d + N^2 - 1}{12 N} = \frac{N}{2} B_2\!\left(\frac{d}{N}\right) - \frac{1}{12 N},$$
     satisfying diagonal Poisson $2 G_N(0) - 2 G_N(1) = 12 N - 12$ (`T1`), off-diagonal Poisson $2 G_N(d) - G_N(d-1) - G_N(d+1) = -12$ (`T2`), exact $\mu_u$-normalization $\sum_{d=0}^{N-1} G_N(d) = 0$ (`T3`), and exact effective resistance $R_{\mathrm{eff}}(0, d) = \frac{d(N - d)}{N}$ (`T4`).
   - Verified `Proposition 2.10` ($j_v(D_1, D_2) = -\beta g_\mu(r(D_1), r(D_2)) = \beta (\Phi(D_1) \cdot \Phi(D_2))$) over $\mathbb{Q}$ across Tate cycles $C_3 \dots C_{10}$, genus-2 theta multigraph $\Theta_3$ (with exact arbitrary-measure formula `T6`), genus-3 $K_4$ (`T7`, axiom-free `[]`), an asymmetric genus-2 5-vertex graph, and good reduction $\{C_0\}$ (`Section 4`, `T20`).

2. **Corrected `Remark 2.11` Measure-Invariance & Effective-Resistance Invariance (`T11–T12`, Check 2):**
   - Formalized `Remark 2.11` over arbitrary finite degree-zero divisor lists (`T11`) and proved measure-invariance of $R_{\mathrm{eff}}(x, y) = g_\mu(x, x) + g_\mu(y, y) - 2 g_\mu(x, y)$ (`T12`), verified across uniform, positive non-uniform, and signed measures ($\sum \mu = 1$).

3. **Explicit Finite-Cutoff Bulk Graph $\Gamma_3$ Poisson Verification (`Proposition 3.15`, `T16–T18`, Check 3):**
   - Built explicit cutoff bulk graphs $\Gamma_3$ over `Tate_C4` (`784` interior pairs), `Theta_3` (`196` interior pairs), and `Good_C0` (`169` interior pairs), verifying `1,149 / 1,149` exact rational Poisson equations $L_u N(u, v) = \delta_v(u) - \mu(u)$ and $\sum_{x \in \Gamma} \mu(x) N(x, y) = 0$ for $N(v, w) = \langle v, w \rangle + g_\mu(r(v), r(w))$.
   - Formalized all 4 Laplacian cases of `Eq. (3.32)` (`T17`), exact Poisson sum cancellation (`T18`), `Lemma 3.10` telescoping identity (`T14`), `Lemma 3.13` constructive flux pigeonhole bound (`T15`), `Theorem 3.17` $h(D_1, D_2) = -N_0(D_1, D_2)$ (`T19`, illustrated on Tate $C_4$ with $i_v/\beta = -2, j_v/\beta = -1/2, h/\beta = -5/2 = -N_0/\beta$), and `Section 4` good-reduction collapse (`T20`).

4. **Manuscript Audit (3 Minor Non-Breaking Typos Identified):**
   - **Line 667 (`Remark 2.11`):** Missing scalar factor $C(z, z)$ on the final term $-\left(\sum_j m_j\right)\left(\sum_i n_i\right)$ (conclusion `= 0` unaffected since both sums vanish; fixed in `T11`).
   - **Line 690 (`Definition 3.1(2)`):** Writes $V(\Gamma_1) = V(\Gamma_0) \cup \mathcal{X}(\mathbb{F})$ instead of $\mathcal{X}^{\mathrm{sm}}(\mathbb{F})$ (next clause and line 694 correctly use $\mathcal{X}^{\mathrm{sm}}$).
   - **Line 1010 (`Lemma 3.13`):** Missing absolute value bars on LHS of `(h(z_{R+1}) - h(z_R)) q^R = |\Delta(z_{R+1})| q^R` (exponent $d(v) - 1$ is exact; fixed in `T15` and Check 4b with $\Delta(v) = -5$).
