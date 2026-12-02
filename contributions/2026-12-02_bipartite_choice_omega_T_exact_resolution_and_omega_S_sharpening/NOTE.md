# Complete Bipartite Choice-Number Thresholds (`arXiv:2612.00371`): Complete Proof of Open Conjecture 2 (`prob:adjoin`) on All of $\mathcal{P}_{\mathsf T}$, Exact Resolution $\Omega_{\mathsf T} = \frac{11}{16}(1 - e^{-1}) > (1 - e^{-1})^2$, and Strict Sharpening $\Omega_{\mathsf S} < \frac{1451}{5^5}$

- **Target Paper:** Julian Allagan, Benkam Bobga Jr., Kevin Pereyra, Fidele F. Ngwane & Shanzhen Gao, *"Beyond the First Two Choice-Number Thresholds of Complete Bipartite Graphs"* (`arXiv:2612.00371`, `math.CO`, Dec 2026).
- **Contribution ID / Sweep / Opportunity:** Contrib `#284` / Sweep `#304` / `OPP-2026-12-02-330` (Cycle `#107`).
- **Verification Artifacts:**
  - Exact zero-float Python verifier: `src/verify_bipartite_choice_omega_T_sharp.py` (`python -W error`, `OVERALL: ALL PASS`, SHA-256 `e3b3fe94070d79298484b91bd702860c4e281efca55390a72b2f62b192b7d66d`, certificate `certificates/bipartite_choice_omega_T_sharp_cert.json`).
  - Zero-dependency Lean 4.36.0 proof: `lean/BipartiteChoiceOmegaTSharp.lean` (`lean -DwarningAsError=true`, `LEAN_EXIT=0`, `41.62s`, `20/20` theorems, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `3` completely axiom-free theorems).

---

## Executive Summary of New Theorems

Allagan et al. (`arXiv:2612.00371`) analyze the asymptotic deficit-2 choosability constant $\Gamma_2 = \min\{p^2, \Omega_{\mathsf T}, \Omega_{\mathsf S}\}$ (where $p = 1 - e^{-1} \approx 0.63212056$), leaving open:
1. **Open Conjecture 2 (`prob:adjoin`, Sharp Adjunction):** Does adjoining a partial 4th list of weight $t \in [0, 1]$ to any 3-list family satisfy $v \ge (1 - e^{-t}) w$?
2. **Open Conjecture 1 at Deficit 2 ($\Gamma_2 = p^2$):** Allagan et al. proved only $\frac{11}{32} \le \Omega_{\mathsf T} \le \frac{11}{16} p$ (Corollary `cor:gamma2lower`), leaving a gap straddling $p^2 \approx 0.39957640$, and established $\Omega_{\mathsf S} \le f_{K_5}(1/5) = \frac{1451}{5^5} = 0.46432$.

We resolve **both** Type-$\mathsf T$ open problems completely by pure algebra and strictly sharpen the upper bound on $\Omega_{\mathsf S}$:

### 1. Theorem A — Complete Resolution of Open Conjecture 2 (`prob:adjoin`) on ALL of $\mathcal{P}_{\mathsf T}$
For EVERY 3-list triangle family with no triple-color overlap and arbitrary 4th list $D$ of weight $t = 1 - z \in [0, 1]$, we prove unconditionally:
$$v(\boldsymbol{x}) \ge (1 - e^{-t})\, w(\boldsymbol{x}).$$
**Pure-Algebraic Homotopy Proof (Formalized End-to-End in Lean 4.36.0):**
- **Exact Subtraction Identity (`pt_F_equals_w_minus_v_exact`):** Enumerating all $|M_3| = 32$ triangle minimal covers (`25` hitting $D$, `7` avoiding $D$) and $|M_4| = 34$ 4-list covers (`9` extra), the defect $F := w - v$ collapses to the exact 7-term polynomial:
  $$F = s_1 s_2 s_3 + \sum_{\text{cyc}} a_{12} s_3 (1 - b_1 - b_2) + \sum_{\text{cyc}} a_{12} a_{13} (1 - b_1).$$
- **Weight-Invariant Radial Homotopy:** Scaling $\lambda \mapsto (\lambda \boldsymbol{b}, \lambda \boldsymbol{c})$ (keeping $a_{ij} + c_{ij}$ and $s_i + b_i$ constant) leaves $w(\lambda) \equiv w$ invariant, interpolates $F(0) = w$ to $F(1) = w - v$, and reduces $F(1) e^t \le w$ to the single polynomial inequality $G(\boldsymbol{x}) := -(F'(1) + t F(1)) \ge 0$ on ALL of $\mathcal{P}_{\mathsf T}$ (since $\frac{d}{d\lambda}(F(\lambda) e^{\lambda t}) = -e^{\lambda t} G(\boldsymbol{x}(\lambda)) \le 0$).
- **Exact 4-Block Master Decomposition (`pt_master_four_block_G_decomposition`):** Over $\mathbb{Z}$ (homogenized by $S \ge 0$),
  $$S^4 G = c_{12} s_3 \operatorname{core}_{12} + c_{13} s_2 \operatorname{core}_{13} + c_{23} s_1 \operatorname{core}_{23} + Q_{AA}^{\mathrm{pure}} + \operatorname{RemPos},$$
  with ZERO overlap across $c_{12}, c_{13}, c_{23}$, every summand of $\operatorname{RemPos}$ manifestly $\ge 0$, and:
  - **Block 1 (`pt_identity_1_K12_plus_s3b1b2`):** Zero-negative-term identity for $K_{12} + s_3 b_1 b_2$.
  - **Block 2 (`pt_core12_four_corner_and_concave_nonneg`):** Exact 4-corner bilinear reduction in $(s_1, s_2)$ + concave-endpoint proof of $(S - a)(a + b_1 + b_2) - 3 b_1 b_2 \ge 0$.
  - **Block 3 (`universal_six_var_sylvester_cholesky_sos`, `universal_U_nonneg_all_nonneg`):** **NEW Universal 6-Variable Sylvester–Cholesky 3-Square Identity** proving $U_6(x, y, w, p, q, r) \ge 0$ for ALL $x, y, w, p, q, r \ge 0$:
    $$2(w^2+xy)(w^3+y^3+xyw)\,U_6 = 2(w^3+y^3+xyw)\big((w^2+xy)p - ywq - xwr\big)^2 + 2x\big((w^3+y^3+xyw)q - y(2w^2+xy)r\big)^2 + yw(w^2+xy)(x+y+w)\big((x-y)^2+(x-w)^2+(y-w)^2\big)r^2 \ge 0.$$
  - **Block 4 (`qaa_pure_interior_dominates_U`, `qaa_case_A_nonneg`, `qaa_case_B_ord3_and_ord2_nonneg`, `qaa_case_B_ord1_eight_square_sos`, `qaa_pure_nonneg_global`):** Multilinear boundary reduction of $Q_{AA}^{\mathrm{pure}} \ge 0$: interior dominates $U_6 \ge 0$; Case A ($a_{23} = 0$) splits into 1-line exact SOS (A2b) and `62/62` positive monomials (A2a); Case B ($e_1 = e_2 = 0$) splits into `49/49` positive monomials (`Ord 3`), 2-square + `47` positive monomials (`Ord 2`), and 8-square + `43` positive monomials (`Ord 1`).
  - **Global Master Theorem (`pt_radial_derivative_G_nonneg_global`):** Combines all 4 blocks to prove $0 \le e_G.\mathrm{eval}\,\mathrm{env}$ universally for ALL $\boldsymbol{x} \in \mathcal{P}_{\mathsf T}$!

### 2. Theorem B — Exact Resolution $\Omega_{\mathsf T} = \frac{11}{16} p > p^2$ (Eliminating Type $\mathsf T$ Completely!)
- **2-Line Pure-Algebraic Proof of $w \ge \frac{11}{16}$ (`triangle_weight_three_var_amgm_sos`, `triangle_weight_sharp_11_16_lower_bound`):** Using $w = 1 - s + s^2 - (a+b)(a+c)(b+c)$, the 3-variable AM-GM sum-of-squares identity $2((x+y+z)^3 - 27xyz) = \sum_{\mathrm{cyc}}(x+y+7z)(x-y)^2$, and the exact cubic factorization $27(16 g(s) - 11) = (4s - 3)^2(15 - 8s) \ge 0$ (equality at $a=b=c=1/4$, $s=3/4$), we obtain $w \ge \frac{11}{16}$ universally.
- **Exact Closure of $\Omega_{\mathsf T}$ (`omega_T_strictly_exceeds_p_squared_rational_cert` — ZERO AXIOMS):** Combining Theorem A with $w \ge \frac{11}{16}$ yields $\Omega_{\mathsf T} = \frac{11}{16}(1 - e^{-1}) \approx 0.43458288$. Using the axiom-free factorial bracket $e \in \left(\frac{685}{252}, \frac{31967}{11760}\right) \subset (2.718, 2.719) < \frac{16}{5}$, we certify:
  $$\Omega_{\mathsf T} = \frac{11}{16} p > \frac{4763}{10960} > \frac{408322849}{1021889089} > p^2,$$
  **completely eliminating Type $\mathsf T$ from deficit-2 Open Conjecture 1** and proving $\Gamma_2 = \min\{p^2, \Omega_{\mathsf S}\}$ unconditionally!

### 3. Theorem C — Strict Sharpening $\Omega_{\mathsf S} < \frac{1451}{5^5}$ (Refuting Local Optimality of $K_5^\circ$!)
- Exact enumeration of all `111` minimal covers on the symmetric $K_5$ ray gives $f_{K_5}(x) = 1 - 10x + 85x^2 - 410x^3 + 1045x^4 - 1024x^5$ (`omega_S_strictly_below_1451_3125_exact_cert` — ZERO AXIOMS):
  - $f_{K_5}(1/5) = \frac{1451}{3125} = 0.46432$,
  - $f'_{K_5}(1/5) = \frac{6}{125} > 0$, proving Allagan et al.'s uniform $K_5^\circ$ witness is **not even a local minimum**!
  - Exact rational witnesses strictly beat $\frac{1451}{3125}$:
    $$f_{K_5}\!\left(\frac{64}{325}\right) = \frac{1\,683\,314\,959\,349}{3\,625\,908\,203\,125} \approx 0.46424644 < f_{K_5}\!\left(\frac{13}{66}\right) = \frac{290\,695\,477}{626\,166\,288} \approx 0.46424645 < \frac{1451}{3125} = 0.46432,$$
    with $f'_{K_5}(64/325) < 0 < f'_{K_5}(197/1000)$ rigorously bracketing the true symmetric minimizer $x^* \approx 0.196925$.

### 4. Theorem D — Independent Exact Audits & Quadratic Sharpening of Corollary `cor:gamma2lower`
- Independent exact enumeration & inclusion–exclusion audit of all 6 enlarged $\mathcal{P}_5$ 3-cover counts (`45, 49, 49, 42, 25, 49`), `ABSG` table values (`N(4,2) = 110`, `N(5,2) = 1320`, `N(6,2) = 19502`), and $U_2(3..5) = (15, 126, 1455)$ (`p5_six_faces_3cover_counts_and_thresholds_cert` — ZERO AXIOMS).
- Universal strict quadratic sharpening of Corollary `cor:gamma2lower` (`corollary_gamma2_quadratic_sharpening`): every $W \in [0, 1]$ with $4W - \frac{8}{245} W^2 \ge 1$ satisfies both Allagan et al.'s $\frac{1}{4} + \frac{1}{1960} < W$ and the strictly tighter bound $\frac{1}{4} + \frac{1}{1960} + \frac{1}{480000} < W$.

---

## Pure-Core Lean 4.36.0 Verification Summary (`20/20`, `0 Classical.choice`, `41.62s`)

Includes a self-contained 1-argument structural-recursion reflective multivariate `Int` polynomial ring normalizer (`poly_ring_soundness`) and positive-monomial prover (`poly_pos_coeffs_nonneg`) with ZERO Mathlib and ZERO `Classical.choice`:
- **3 completely axiom-free theorems** (`omega_T_strictly_exceeds_p_squared_rational_cert`, `omega_S_strictly_below_1451_3125_exact_cert`, `p5_six_faces_3cover_counts_and_thresholds_cert`),
- **17 constructive `[propext, Quot.sound]` theorems** covering every link of Theorems A, B, and D end-to-end.
