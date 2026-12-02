# Exponential Lower Bounds on SDP Relaxations for CSPs: Optimal-Base Noise Splitting, Pair-Product Falling-Factorial Sharpening, & Combined Exponent Gains

- **Original Paper:** Pravesh K. Kothari and Andrew D. Lin (Princeton University), *"Exponential Lower Bounds on Semidefinite Programming Relaxations for CSPs"*, [arXiv:2612.02300](https://arxiv.org/abs/2612.02300) (2026).
- **Author Attribution Policy:** The $\exp(\Omega(\sqrt{n}))$ SDP extended-formulation lower bound for pairwise-uniform CSPs (`thm:main`, `thm:mainformal`), the recursive noisy matrix-factorization lemma (`thm:factorize`), the Fourier-moment separating functional bound (`thm:bound`, `lem:matrix2`), and the PSD-rank lift (`thm:key-technical`, `thm:cspbound`) belong to Pravesh K. Kothari and Andrew D. Lin (arXiv:2612.02300). Our contribution proves three multi-stage exponential sharpenings within the exact same proof architecture and machine-checks all algebraic certificates in Lean 4.36.0.

## Summary of New Results

1. **Optimal-Base Sharpening of Lemma `thm:factorize` ($4.5^p$ for All $p \ge 2$; Asymptotic $(4e\ln 2)^p \approx 7.537^p$):**
   Generalizing the recursive noise-splitting parameter to $\theta = c^{-1/p}$ for arbitrary $c \in (1, 4)$ (replacing the fixed $c = 2$, which also discarded $(2e\ln 2)^p \approx 3.768^p$), concavity of $x \mapsto 1 - c^{-x}$ on $[0, 1/2]$ at $c = 3$ certifies $2e(1 - 3^{-1/p}) > \frac{9}{2p}$ for all $p \ge 2$, sharpening Lemma `thm:factorize` by $4 \cdot (2/9)^p$ (an exponential $4.5^p$ gain) and approaching $(4e\ln 2)^p > 7.53^p$ as $c \to 4^-$. We also verify the $p = 1$ edge case ($2/e + 1/4 < 1$), the $n\log(1/\rho) < 1$ edge case of $\ell$, and exact tightness ($1/4$) of the matrix-variance contraction.

2. **Symmetric Pair-Product Sharpening of Lemma `lem:matrix2` ($4 \to \sqrt{8}$, Extra $(\sqrt{2})^p$ Factor):**
   Proves universally in Lean 4 (`pair_product_lower_bound`, `falling_fact_sq_ge_geom`) that $(h-k)(h-(p-1-k)) \ge h(h-p+1)$ for all $0 \le k \le p-1$, so $\prod_{k=0}^{p-1}(h-k) \ge (h(h-p+1))^{p/2} \ge (d/\sqrt{8})^p$. This sharpens Lemma `lem:matrix2` from $(4m/(nd))^p$ to $(\sqrt{8}m/(nd))^p$ with zero Stirling approximation.

3. **Combined Exponential Sharpenings of Theorems `thm:key-technical` & `thm:cspbound`:**
   - Combining (1) and (2) increases the base inside $(\cdots)^{p/2}$ in Theorem `thm:key-technical` by $9/\sqrt{2} > 6.36$ (net exponential gain $\frac{1}{2}(9/\sqrt{2})^{p/2} > \frac{1}{2}(2.52)^p$).
   - When $4 \mid d$ (as enforced in Theorem `thm:mainformal`), using exact $p = d/4$ rather than $p \le d/2$ adds an exact $4^{p/2} = 2^{d/4}$ factor, increasing the base of Theorem `thm:cspbound` from $\varepsilon B$ to $18\sqrt{2}\,\varepsilon B > 25.45\,\varepsilon B$.

## Verification Artifacts

- **Pure-$\mathbb{Z}/\mathbb{Q}$ Verifier:** `verify_sdp_csp_lower_bounds_sharp.py` (`python -W error`, `AST_AUDIT: 0/0/0`, `SHA256-16: f72da3e91b0ae50c`, `OVERALL: ALL PASS`).
- **Lean 4.36.0 Formalization:** `SDPLowerBoundsSharp.lean` (`lean -DwarningAsError=true`, `5/5` theorems, `0 sorry`, `0 Classical.choice`, `1` ZERO-AXIOM + `1` `[propext]`-only theorem).
