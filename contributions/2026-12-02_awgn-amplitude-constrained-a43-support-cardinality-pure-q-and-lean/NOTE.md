# Amplitude-Constrained AWGN Support Cardinality Lower Bound $A^{4/3}$ (`arXiv:2612.01667`): Pure-$\mathbb{Q}$ Certified Constant & Lean 4.36.0 Algebraic Verification

- **Original Paper:** I Made Tristan Hope Firdaus, Luca Barletta (Politecnico di Milano) & Alex Dytso (Qualcomm Flarion Technology), *An $A^{4/3}$ Lower Bound on the Support Cardinality of the Amplitude-Constrained AWGN Channel*, [arXiv:2612.01667](https://arxiv.org/abs/2612.01667) (Dec 2026).
- **Hub Attribution & License:** Independent zero-float pure-$\mathbb{Q}$ certification and Lean 4.36.0 algebraic formalization by Lluis Eriksson (`editor@airr.science`, MIT for code/Lean, CC-BY-4.0 for notes). All underlying information-theoretic theorems (`lem:comparison_inequalities`, `lem:capacity_bounds`, `thm:local_cardinality_bound`, `prop:local_probability_mass_bound`, `lem:riemann_sum_lower_bound`, `thm:main`) are explicitly credited to Firdaus, Barletta & Dytso.

## 1. Original Results Verified

1. **Pure-$\mathbb{Q}$ Certified Headline Constant (`Theorem 2` / `thm:main`):**
   - Using zero-float Machin arctan brackets for $\pi$, exact integer square-root brackets for $\sqrt{\pi}$, and alternating Taylor series for $e$ and $e^{-b_0}$ with $b_0 = 2/\sqrt{\pi} + 1/\pi$, we certify purely over $\mathbb{Q}$:
     - $b_0 \in (1.4466, 1.4468)$, $c_1 = (1 - e^{-b_0})/b_0 \in (0.5285, 0.5287)$, $c_2 = e - 1 \in (1.71828, 1.71829)$;
     - $\beta_{\max} = (4 c_2 / c_1)^{-1/3} \in (0.4252, 0.4253)$, strictly certifying Figure 1's parameter $\beta = 0.4 < \beta_{\max}$;
     - Leading constant $C_\star = \frac{1}{4}(c_1 / (4 c_2))^{1/6} \in (0.163027, 0.163029)$ (matching the paper's `0.163028`), certified via cross-multiplied 6th powers directly in the Lean 4 kernel with zero axioms!
2. **KKT Comparison Inequalities (`Lemma 3` / `lem:comparison_inequalities`):**
   - Formalized constructively over an ordered ring in Lean 4: from $f - c = c g \rho$ with $c \ge 0$ and $0 \le c_1 \le \rho \le c_2$, both $(f - c) g \ge c_1 c g^2$ and $(f - c)^2 \le c_2 c (f - c) g$ hold without any `Classical.choice`.
3. **Shannon–McKellips Reference-Density Sandwich (`Lemma 4` / `lem:capacity_bounds`):**
   - Formalized strict non-emptiness $(2A + s)^2 > 4A^2 + s^2$ and exact $O(A^{-2})$ gap $1/(2A) - 1/(2A + s) \le s/(4A^2)$ for $s = \sqrt{2\pi e}$, verified across $A \in \{1, 2, 5, 10, 100, 1000\}$.
4. **Interior Weight Shift & Dual-Proof Unification (`Proposition 1`, `Lemma 6`, `Theorem 2`):**
   - Formalized the exact interior weight shift bound $A^2 - y^2 \ge A^2 - t^2 - 2Ar$ for $|y|, |t| \le A$ and $|y - t| \le r$ (Proposition 1, eq. (1933)), verified the semicircle lower Riemann sum convergence to $\pi/2$ purely in $\mathbb{Q}$ ($N = 200$), and confirmed exact algebraic equivalence of Proof 1 (Toeplitz moment matrices) and Proof 2 (Gaussian deconvolution) yielding the identical exponent $1/3 + 1 = 4/3$ and prefactor $\sqrt{\beta}/4$.

## 2. Independent Verification Artifacts

- **Zero-float Python verifier:** `src/verify_awgn_a43_cardinality.py` — `python -W error`, `AST_AUDIT: 0/0/0`, `SHA256-16: 4aa8b4fdb7b6f2c5`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 formalization:** `lean/AWGNA43Cardinality.lean` — `lean -DwarningAsError=true`, `5/5` theorems (`0 sorry`, `0 warnings`, `0 Classical.choice`, `2` axiom-free), `1.69s`.
