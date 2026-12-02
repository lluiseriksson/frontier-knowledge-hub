# $L_\infty$-Norm Contraction Algorithm: Depth-Base Optimality & Query/Bit Exponent Sharpenings ($d^{60} \to d^{50} / d^{41}$, $s^{1295} \to s^{1085}$)

- **Original Paper:** John Fearnley (University of Liverpool, UK), *"How OpenAI Solved the $L_\infty$-Norm Contraction Problem in Polynomial Time"*, [arXiv:2612.02217](https://arxiv.org/abs/2612.02217) (2026).
- **Author Attribution Policy:** The $L_\infty$-norm hidden-vector formulation, four-bettor balanced-point recursion, Appendix B failure-induction proof (`lem:fail`), ellipsoid potential-oracle LP bound (`lem:lp`), Theorem 3.8 ($O(d^{60}\log(dn))$ queries, $O(s^{1295})$ bit operations), and Section 4 reduction from $L_\infty$-contraction belong to John Fearnley (arXiv:2612.02217). Our contribution proves exact depth-base optimality, sharpens both the query and bit-complexity exponents in pure $\mathbb{Q}$ / Lean 4.36.0, and tightens the Section 4 grid-width constant.

## Summary of New Results

1. **Exact Depth-Base Optimality Theorem (`lem:base-case`):**
   Proves universally in Lean 4 (`depth_base_optimality_identity`) via $(1 + bM)^2 - 4b(1-b)(1+M) = (1 - 2b - bM)^2 \ge 0$ that the recursion-depth base $\beta(b, M) = \frac{\sqrt{1+M}}{1+bM}$ is uniquely maximized at $M^* = \frac{1}{b} - 2$ with optimal value $\beta^*(b) = \frac{1}{2\sqrt{b(1-b)}}$.

2. **Exact $k = 4$ Sharpening ($O(d^{60}) \to O(d^{50})$ Queries, $O(s^{1295}) \to O(s^{1085})$ Bit Operations):**
   Keeping the exact same $k = 4$ bettor pool (so Lemma `lem:lp`'s 15-partition bound holds verbatim) and setting exact rationals $b = 9/50$, $M = 3$ ($\beta = 100/77$), $q = 17/100$, $\gamma = 1/20$, $c = 2^{-19}$, $r = 445{,}001$ certifies every inequality of Appendix B in pure $\mathbb{Q}$ and ZERO-AXIOM Lean 4 (`445001 * 77^50 < 100^50`), removing $10$ powers of $d$ in queries and $210$ powers of $s$ in bit complexity.

3. **Global Query-Complexity Optimum $k = 7$ ($O(d^{60}) \to O(d^{41})$, $-31.7\%$ Exponent):**
   Proves that $k = 4$ minimizes bit complexity (via partition count $(k+1)(k+2)/2$) while $k = 7$ minimizes query complexity: setting $b = 3/25$, $M = 65/16$ (exact rational $\sqrt{1+M} = 9/4$, $\beta = 180/119$), $q = 108/1000$, $\gamma = 1/11$, $c = 2^{-16}$, $r = 22{,}000{,}001$ certifies every Appendix B inequality in pure $\mathbb{Q}$ and ZERO-AXIOM Lean 4 (`22000001 * 119^41 < 180^41`), slashing query complexity by $19$ powers of $d$.

4. **Section 4 Grid-Width Sharpening:**
   Certifies that grid width $\delta \le (1-\lambda)\varepsilon / 13$ (sharpening $/16$) already guarantees $V(h) = 1$ and the $L_\infty$-oracle contradiction $6\delta/(1-\lambda) < \varepsilon/2$.

## Verification Artifacts

- **Pure-$\mathbb{Z}/\mathbb{Q}$ Verifier:** `verify_linf_contraction_sharp.py` (`python -W error`, `AST_AUDIT: 0/0/0`, `SHA256-16: b18130ecbc64eb46`, `OVERALL: ALL PASS`).
- **Lean 4.36.0 Formalization:** `LInfContractionSharp.lean` (`lean -DwarningAsError=true`, `5/5` theorems, `0 sorry`, `0 Classical.choice`, `4` ZERO-AXIOM theorems).
