# Bimodule Grothendieck Inequalities for Fusion Categories (arXiv:2612.10373)

- **Source:** Jincheng Wan, Jinsong Wu, *Bimodule Grothendieck Inequalities for Fusion Categories* ([arXiv:2612.10373](https://arxiv.org/abs/2612.10373))
- **Python verifier:** [verify_fusion_bimodule_grothendieck_kms.py](verify_fusion_bimodule_grothendieck_kms.py) (pure stdlib, zero floats)
- **Lean 4.36.0 module:** [FusionBimoduleGrothendieckKms.lean](lean/FusionBimoduleGrothendieckKms.lean) (20 Init-only theorems, `ALL_ZERO_BAD` axioms)

## Mathematical Summary

1. Exact rational verification of Theorem `th:bound`: $\mathscr{U}(A) \ge 0.71468503372\,\mathscr{V}(A)$ giving the matrix Grothendieck bound $\mathbf{K}^G \le 1.39921778 < 1.4 < K_G^{\mathbb{C}}$.
2. Type $\mathrm{III}_\lambda$ same-subtype KMS inequalities (`thm:same_lambda`): $\|T\|_{\infty \to 1} \le \|T\| = \|T\|_{\mathrm{KMS,RC}} \le C_T \|T\|_{\infty \to 1}$ with $C_+ = 9\pi^2/64 < \mathbf{K}^G < \pi/2 < 2$.
3. Different-type $\mathrm{III}_{a^2} \subset \mathrm{III}_a$ KMS lower-bound ratio $(1+a)/(2\sqrt{a}) > 1$ for $0 < a < 1$, plus two-box projection idempotence and cyclic corner trace uniformity.
