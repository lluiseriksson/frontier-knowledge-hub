# User Batch A-4: Exact Zero-Float Algebraic Certification of Large-$N$ Perturbative RG Crossings in the $O(N)$ NLSM vs. Vector $\phi^4$ Model (`arXiv:2611.40136`)

- **Original Paper:** Abouzeid M. Shalaby, *Universality between the $O(N)$ nonlinear sigma model and the vector $\phi^4$ model in view of the perturbative renormalization group*, `arXiv:2611.40136` (2026).
- **Attribution & Provenance:** All original 4-loop $2+\varepsilon$ RG analysis, optimal-truncation derivation of $\nu = (N-2)/(N-1)$, comparison with the 7-loop $4-\varepsilon$ $\phi^4$ series, and Hypergeometric–Meijer resummation belong strictly to Abouzeid M. Shalaby (`arXiv:2611.40136`). Our zero-float rational $\zeta(3)$ bracket, exact partial-fraction identity, and zero-`Classical.choice` Lean 4.36.0 formalization of all RG crossover thresholds below are our independent verified contributions.

## Executive Summary of Independent Verification & Formalization

1. **Exact Effective Expansion Parameter Crossover ($N > 7$, Theorem 1):**
   Formally proves $\frac{1}{N - 2} < \frac{3}{N + 8} \iff N \ge 8$ (exact equality $\frac{1}{5} = \frac{3}{15}$ at $N = 7$), certifying that the $2+\varepsilon$ NLSM effective parameter $\frac{1}{N-2}$ is strictly smaller than the $4-\varepsilon$ $\phi^4$ parameter $\frac{3}{N+8}$ for all $N > 7$.

2. **Exact 4-Loop Partial-Fraction Identity & Non-Decreasing $\eta$ Ratio (Theorems 2–3):**
   Proves universally over $\mathbb{Z}$ (`c3_partial_fraction_identity`) that for $M = N - 2$,
   $$c_3(N) = -\frac{30 - 14N + N^2 + (54 - 18N)\zeta(3)}{4M^3} = -\frac{1}{4M} + \frac{18\zeta(3) + 10}{4M^2} - \frac{18\zeta(3) + 6}{4M^3},$$
   verifying Shalaby's numerical coefficients $7.9093$ and $-6.9093$ (`(18*z3+10)/4 ∈ (7.9092, 7.9093)`) and certifying $|T_2 / T_1| = \frac{N-1}{N-2} > 1$ for all $N \ge 3$ in the $\eta$ series.

3. **Zero-Float Rigorous Certification of Both 4-Loop Crossings (`N* ∈ (11.58, 11.59)` & `N_0 ∈ (32.73, 32.75)`, Theorem 4):**
   Deriving a rigorous pure-$\mathbb{Q}$ bracket $\zeta(3) \in (\frac{1202056}{1000000}, \frac{1202057}{1000000})$ via exact 800-term partial sum + integral tails, we certify in the Lean 4 kernel (**ZERO-AXIOM**) that:
   - $T_4 > T_3$ for all integer $3 \le N \le 11$ (confirming two-loop optimal truncation $\nu = \frac{N-2}{N-1}$!) and $T_4 < T_3$ for all $N \ge 12$, with crossing $N^* \in (11.58, 11.59)$;
   - $c_3(N) > 0$ for all integer $3 \le N \le 32$ and $c_3(N) < 0$ for all $N \ge 33$, with sign change $N_0 \in (32.73, 32.75)$.

## Verification Artifacts

- Pure-stdlib zero-float verifier: `verify_on_nlsm_phi4_rg_crossings.py` (`AST_AUDIT: 0/0/0`, `OVERALL: ALL PASS`).
- Zero-dependency Lean 4.36.0 formalization: `ONNLSMPhi4RGCrossings.lean` (`lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `1` ZERO-AXIOM kernel certificate).
