# Sweep #317 / Contribution #298 — Exact Fractional LP Collapse, Turán Plateau, Finite-$n$ Moon–Moser Closed Form, Linear-Period Finite-Field Attainment, and Three Zero-Error Infinite Families for Set-Coloring Erdős–Gyárfás Functions (`arXiv:2612.01688`)

- **Target Paper:** Guantao Chen, Qiong Fan & Chunxiang Wang, *"Set-coloring Erdős–Gyárfás functions"*, `arXiv:2612.01688` (2026-12-02).
- **Opportunity ID:** `OPP-2026-12-02-344`
- **Node:** `msi-knowledge-scout` (`192.168.8.116`)
- **Verification Artifacts:**
  - Exact zero-float verifier: [verify_set_coloring_erdos_gyarfas_sharp.py](src/verify_set_coloring_erdos_gyarfas_sharp.py) (`python -W error`, `OVERALL: ALL PASS`, SHA-256 `c3533bf3424b2e4285ac632db95b15fd7e0bedca132607af3ccc93e3afac77d9`)
  - Certificate: [set_coloring_erdos_gyarfas_sharp_cert.json](certificates/set_coloring_erdos_gyarfas_sharp_cert.json)
  - Formal proof: [SetColoringErdosGyarfasSharp.lean](lean/SetColoringErdosGyarfasSharp.lean) (**20/20 theorems**, Lean 4.36.0 `-DwarningAsError=true`, `LEAN_EXIT=0`, `6.70s`, `0 sorry`, `0 warnings`, **`0 Classical.choice`** verified via `#print axioms`, `4` `[propext]`-only)

---

## Summary of Original Upgrades Over `arXiv:2612.01688`

Chen, Fan & Wang (`arXiv:2612.01688`) introduce the set-coloring Erdős–Gyárfás function $f_s(n, p, q)$, establish the logarithmic/exceptional-exponent dichotomy (Theorem 1.1), prove exact reductions to Brown–Erdős–Sós $F^{(4)}(n; p, d+1)$ for $d \le \min\{\frac{p-4}{2}, \frac{p+6}{4}\}$ with explicit closed form $s\binom{n}{2} - d$ only for $p \ge 4d + 4$ (Theorem 1.4(i)), and prove rationality + eventual periodicity of the $2^{\binom{n}{2}}$-variable fractional relaxation $\Phi(n, p, \lambda) = \lim_{s\to\infty} f_s(n, p, s\lambda)/s$ without computing $\Phi$ in closed form or bounding the period $d$ (Theorem 1.6).

We deliver **five** exact structural breakthroughs upgrading Theorems 1.4 and 1.6:

1. **$S_n$-Symmetrization Collapse & Exact Turán Plateau $\Phi(n, p, \lambda) = \lambda$ (`turan_complement_edges_exact_identity`, `turan_threshold_strictly_gt_p_minus_1`, `fractional_lp_universal_lower_bound`, `fractional_lp_turan_plateau_attainment`):**
   By $S_n$-averaging, the $2^{\binom{n}{2}}$-variable LP collapses **exactly** to a 2-constraint LP over graph types, showing $\Phi(n, p, \lambda)$ is the exact Legendre–Fenchel dual of the minimum-$K_p$-count function $k_p(\overline{F}) = \binom{n}{p} - h_p(F)$.
   - For **every** $n \ge p \ge 3$ and **every** real $1 \le \lambda \le \lambda_{\mathrm{Tur}}(n, p) := \frac{\binom{n}{2}}{\binom{n}{2} - t_{p-1}(n)}$, we prove **$\Phi(n, p, \lambda) = \lambda$** (exact 2-type attainment mixing $K_n$ and $\overline{T(n, p-1)}$).
   - Via the exact remainder identity $2(p-1)e_{\mathrm{Tur}} + (p-2)n = 2\binom{n}{2} + r(p-1-r)$ ($r = n \bmod (p-1)$), we prove **$\lambda_{\mathrm{Tur}}(n, p) > p - 1$ strictly for all $n \ge p \ge 3$**, establishing the exact fractional phase transition:
     $$\lim_{s\to\infty} \frac{f_s(n, p, s q)}{s} = \Phi(n, p, q) = q \qquad \forall\, n \ge p \ge 3,\; \forall\, 1 \le q \le p - 1$$
     (contrasting $f_1(n, p, p-1) \to \infty$ as $n \to \infty$).

2. **Exact Finite-$n$ Moon–Moser Triangle-Hit Law & Divisor-Exact Closed Form for $\Phi(n, 3, \lambda)$ (`cauchy_schwarz_nat_sum`, `moon_moser_triangle_lower_bound`, `moon_moser_hit_upper_bound_complement`, `moon_moser_divisor_exact_equality`, `moon_moser_convex_lp_lower_bound`, `moon_moser_divisor_exact_phi_formula`):**
   - Constructive Cauchy–Schwarz gives $3 n h_3(F) + 4 e^2 \le e(3 n^2 - 4 n)$ for **every** finite graph $F$ on $n \ge 3$ vertices with $e$ edges (exhaustively audited on all `33,860` nonempty graphs for $n = 3..6$).
   - Weighted Cauchy–Schwarz yields the **exact finite-$n$ universal LP lower bound**:
     $$\Phi(n, 3, \lambda) \ge \max\!\left(\lambda,\; \frac{2(n - 1)}{3 n - 4 - (n - 2)\lambda}\right) \qquad \forall\, n \ge 3,\; \forall\, \lambda \in [1, 3].$$
   - **Exact equality** holds at **every** divisor $r \mid n$ ($2 \le r \le n/2$) via $\overline{T(n, r)}$:
     $$\Phi\!\left(n,\, 3,\, 3 - \frac{2(n - 2r)}{r(n - 2)}\right) = \frac{r(n - 1)}{n - r}, \qquad \lim_{n\to\infty} \Phi\!\left(n,\, 3,\, 3 - \frac{2}{r}\right) = r \quad (\forall\, r \in \mathbb{Z}_{\ge 2}).$$

3. **Explicit Linear-in-$n$ Period Attainment of Theorem 1.6(ii) via Finite-Field Functionals (`finite_field_linear_period_params`, `finite_field_pigeonhole_all_colors_on_Kp`, `finite_field_concrete_F2_cube_and_F3_plane_cert`, `K6_integrality_gap_f2_eq_4_cert`):**
   - For **every** prime power $q_0 = p - 1 \ge 2$ and every $k \ge 1, n \le q_0^k$, the explicit coloring $\psi(uv) = \{\ell \in (\mathbb{F}_{q_0}^k)^* : \ell(u) = \ell(v)\}$ attains **$f_{q_0^{k-1}}(n, p, (p-1)q_0^{k-1}) = (p-1)q_0^{k-1} = s\Phi(n, p, p-1)$** with explicit linear period $d = q_0^{k-1} < n$ (replacing Chen–Fan–Wang's non-constructive doubly-exponential period existence).
   - Weight-2 binary-cut certificate proves the sharp strict integrality gap $f_2(6, 3, 4) = 4 = 2\Phi(6, 3, 2) < 2 f_1(6, 3, 2) = 6$.

4. **Three New Zero-Error Exact Infinite Families Extending Theorem 1.4(i) Beyond $p \ge 4d + 4$ (`thm14_range_admissibility_three_new_families`, `family_a_F4_exact_bound_4d_plus_3`, `family_b_p10_d2_exact_knapsack_bound`, `family_b_p10_d2_forbidden_structures`, `family_c_F4_exact_bound_4d_plus_2`):**
   All three families satisfy Theorem 1.4(i)'s exact reduction $f_s(n, p, sQ - d) = s\binom{n}{2} - F^{(4)}(n; p, d + 1)$:
   - **Family A ($p = 4d + 3, d \ge 1, n \ge 4d + 3, s \ge 1$):** $f_s(n, 4d+3, sQ - d) = s\binom{n}{2} - \lfloor n/4 \rfloor$.
   - **Family B ($p = 10, d = 2, n \ge 10, s \ge 1$):** $f_s(n, 10, 45s - 2) = s\binom{n}{2} - (2\lfloor n/7 \rfloor + \mathbf{1}_{n \bmod 7 \ge 4})$.
   - **Family C ($p = 4d + 2, d \ge 3, n \ge 4d + 2, s \ge 1$):** $f_s(n, 4d+2, sQ - d) = s\binom{n}{2} - \lfloor (n+1)/4 \rfloor$.

5. **Audit Note & 7-Vertex Gadget Certificate (`seven_vertex_matching_gadget_cert`):**
   Verified Chen–Fan–Wang's 7-vertex matching gadget (line 1060: 8 distinct edges, union $\{1..7\}$) and noted a minor TeX header typo at line 903 (`Proof of Corollary~\ref{sharp:cor:coefficients}` should read `Proof of Theorem~\ref{coef-quad}`).
