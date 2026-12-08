# Population Robustness and Uncertainty Quantification under Local Tilts

- **arXiv ID:** `2612.10912` (`math.ST`)
- **Authors:** Chen Cheng, Dmitriy Drusvyatskiy, John Duchi, Rohith Kuditipudi
- **Paper:** *Population Robustness and Uncertainty Quantification under Local Tilts*
- **Corpus Coordinates:** Batch 250 (`#1956`), `SW=19963`, `CN=18467`

## Summary of Verified Results

1. **Exact Local-Tilt Population Estimator & Influence Functional (`eqn:local-h-estimate`, `eqn:tilted-loss`):**
   Pure-`Fraction` verification of strongly convex quadratic losses $L_h(\theta) = P[(1+h(Z))\ell_\theta(Z)]$ confirms exact solution $\theta(h) = \theta_0 + t \nabla\theta_0[h] + O(t^2)$ matching $-H_0^{-1} P[h(Z)\nabla\ell_{\theta_0}(Z)]$ and empirical sandwich variance $\Sigma_n = [I; V_n]^\top \dots [I; V_n]$.
2. **Product Glivenko-Cantelli Polarization Bound & Quadratic Margin (`proof-estimation.tex`, `proof-examples.tex`):**
   Exact rational checks verify $|P_n fg - Pfg| \le \frac{1}{2}(|P_n(f+g)^2 - P(f+g)^2| + |P_n f^2 - P f^2| + |P_n g^2 - P g^2|)$ and the strongly convex uniform boundary floor $\lambda r^2 / 8 - 2\|P_n - P\|_{\tilde{\mathcal L}}$.
3. **Constructive Lean 4.36.0 (`Init`-only):**
   `lean/LocalTiltPopulationRobustness.lean` establishes 20 axiom-clean constructive theorems (`ALL_ZERO_BAD`, `-DwarningAsError=true`) for polarization identities, tilted empirical loss decompositions, quadratic coercivity margins, and contraction stability.

## Verification

- Python (`python -W error verify_local_tilt_population_robustness.py`): zero-float exact rational verification.
- Lean 4.36.0 (`lean/LocalTiltPopulationRobustness.lean`): 20/20 verified theorems, zero `sorry`/`omega`/`simp`/`Classical.choice`.
