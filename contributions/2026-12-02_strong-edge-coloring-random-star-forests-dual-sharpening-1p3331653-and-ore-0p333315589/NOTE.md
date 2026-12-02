# Strong Edge Coloring via Random Star Forests (`arXiv:2612.02357`): Pure-$\mathbb{Q}$ Audit, Dual Sharpening of Both World-Record Bounds ($1.3331653\,\Delta^2$ & $0.333315589\,\theta^2$), and Structural Ceiling

- **Original Paper:** Runze Wang (Augustana College), *"Strong edge coloring via random star forests"*, [arXiv:2612.02357](https://arxiv.org/abs/2612.02357) (2026).
- **Author Attribution & Provenance:** The random star-forest + finite projective plane coloring architecture, Lemma 3.1 (extension), Lemma 4.1 (early centers), Lemma 4.2 (5-sample covariance), Section 5 analysis, and Section 6 Ore-degree reduction are due to **Runze Wang** (`arXiv:2612.02357`). The exact pure-$\mathbb{Q}$ full-proof audit, strictly sharpened rational parameter tuples for both Theorem 1.1 and Theorem 1.2, 5th-order alternating-series $J(r)$ bound, structural $s < 2/3$ ceiling proof, and Lean 4 formalizations below are independent verified contributions by **Lluis Eriksson** (`editor@airr.science`).
- **Verification Artifacts:**
  - Pure-stdlib zero-float verifier: [verify_strong_edge_coloring_sharpening.py](src/verify_strong_edge_coloring_sharpening.py) (`python -W error`, `AST_AUDIT: 0/0/0`, `SHA256-16: 62fae0510d3d72bb`, `OVERALL: ALL PASS`)
  - Formal proof: [StrongEdgeColoringSharp.lean](lean/StrongEdgeColoringSharp.lean) (Lean 4.36.0 `-DwarningAsError=true`, **5/5 theorems**, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, **`1` zero-axiom theorem** verified via `#print axioms`)
- **Licenses:** Code & Lean 4 formalization under MIT; exposition under CC-BY-4.0.

---

## 1. Original Author's Results (`arXiv:2612.02357`)

Runze Wang breaks the $4/3$ barrier for the Erdős–Nešetřil strong chromatic index conjecture, proving $\chi'_s(G) \le 1.333168\,\Delta^2$ for sufficiently large maximum degree $\Delta$ (Theorem 1.1, margin $\frac{4}{3} - c = \frac{31}{187500} \approx 165.33\times 10^{-6}$ below $4/3$) and $\chi'_s(G) \le 0.333315874\,\theta^2$ for sufficiently large Ore degree $\theta = \max_{uv\in E(G)}(d(u)+d(v))$ (Theorem 1.2, margin $\frac{1}{3} - C \approx 17.459\times 10^{-6}$ below $1/3$), using $\omega_0 = 2607/1987$ from Kumar–Mohar–Pragada.

## 2. Our Verified Exact-$\mathbb{Q}$ Audit, Dual Sharpening & Structural Ceiling

1. **Complete Zero-Float Pure-$\mathbb{Q}$ Audit of Wang's Original Proof:**
   - Every rational inequality across Sections 3–6 (using an exact rational upper bound $e < \sum_{k=0}^{10} \frac{1}{k!} + \frac{1}{10\cdot 10!}$ and exact polynomial concavity certificates for $\Phi(w)$) is verified in `fractions.Fraction` for Wang's baseline tuple (`c = 1.333168`, `C = 0.333315874`).

2. **Strict Dual Sharpening of BOTH Headline Theorems (`+1.63%` Extra Margin Below $4/3$ and $1/3$):**
   - **Theorem 1.1 Sharpening:** By jointly optimizing the rational parameters $(s, p, p_0, b_0, \gamma, A, t_{\mathrm{cut}}, c_\rho, c_J, \rho_{\mathrm{small}}, \rho_{\mathrm{cut}}, \sigma_{\mathrm{cap}}, \alpha, \lambda) = (\frac{6033}{10000}, \frac{1296}{1000}, \frac{1312}{1000}, \frac{13}{1000}, \frac{188}{1000}, \frac{735}{1000}, \frac{553}{1000}, \frac{4282}{10000}, \frac{137}{1000}, \frac{12}{1000}, \frac{220}{1000}, \frac{662}{1000}, \frac{565}{1000}, \frac{305}{1000})$ with $\varepsilon^* = \frac{3706}{10^6}$ and $\kappa^* = \frac{29229}{5125}$, every single inequality of Sections 3–5 holds strictly in pure $\mathbb{Q}$, cutting Theorem 1.1 from **`1.333168 \Delta^2`** to **`1.3331653 \Delta^2`** (margin $\frac{4}{3} - c^* = \frac{5041}{30000000} \approx 168.03\times 10^{-6}$, **$> +1.63\%$** improvement below $4/3$).
   - **Theorem 1.2 Sharpening:** Combining $c^* = 1.3331653$ with the exact **5th-order alternating-series lower bound** $J(r) = \sum_{k=0}^\infty \frac{(-r)^k}{\prod_{j=1}^{k+1}(j-r)} > J_5(r)$ (tightening Wang's 3rd-order bound $1.097013 \to 1.0970282$) and $(u^*, \xi^*) = (\frac{105607}{10^6}, \frac{4}{10^5})$ strictly cuts Theorem 1.2 from **`0.333315874 \theta^2`** to **`0.333315589 \theta^2`** (**$> +1.63\%$** improvement below $1/3$).
   - All headline transfer-ratio, extension-margin, improvement, and Ore-degree inequalities are certified **with ZERO axioms** in Lean 4 (`sharpened_thm1_1_and_thm1_2_certificates`).

3. **Exact Structural Ceiling of the 5-Sample Star-Forest Method (Lean 4 `structural_ceiling_phi0`):**
   - At $w = 0, Z = 2$, the Cauchy–Schwarz lower bound satisfies $\Phi(0) \le (2\alpha - 2\alpha^2)r \le \frac{r}{2} = \frac{1}{s} - \frac{1}{2}$ (proved algebraically via $2q^2 - 4(2pq - 2p^2) = 2(q - 2p)^2 \ge 0$), proving $s < 2/3$ is a hard structural barrier for this framework and quantifying why Wang's $s \approx 0.60$ is near the theoretical ceiling under $\omega_0 = 2607/1987$.
