# Notes on arXiv:2612.07704 — Exponential SPDEs in the L¹ Regime and Polish GMC State Spaces

- **arXiv ID:** `2612.07704`
- **Title:** *Langevin dynamics for weighted exponential models in the $L^1$ regime*
- **Authors:** Ilya Chevyrev, Michael Hofstetter
- **Domain:** Singular SPDEs / Gaussian Multiplicative Chaos / Stochastic Quantisation (`math.PR`)

## Core Mathematical Structure Verified

1. **Subcritical Charge Window & H\"older Dual Identity (`eq:gamma_definition`, `eq:GMC_constraint`):**
   For compactly supported charge measure $\nu$ on $[-\overline{\alpha}, \overline{\alpha}]$ with $\overline{\alpha} < \sqrt{8\pi}$, let $\gamma = \overline{\alpha}^2 / (4\pi) \in (0, 2)$. Fix $p \in (1, 2)$ with H\"older conjugate $p' = p/(p-1) > 2$ (satisfying $1/p + 1/p' = 1$). The two-sided subcritical regularity condition is:
   $$1 < p < \frac{2}{\gamma}, \qquad \gamma(p-1) < \kappa < \frac{2}{p'}.$$
   The non-emptiness of the $\kappa$-interval holds because $2/p' = 2(p-1)/p$, so:
   $$\frac{2}{p'} - \gamma(p-1) = \frac{(p-1)(2 - \gamma p)}{p} > 0 \iff \gamma p < 2 \iff p < \frac{2}{\gamma}.$$
   Furthermore, $p' > 2 \implies 2/p' < 1$, guaranteeing $\kappa < 1$ and strictly bounded heat potentials.

2. **Remainder Space Exponent & Full State Set (`eq:M_choice`, `def:state`):**
   Setting $\mfS = \mfC + L^M(\mathbb{T}^2) \subset C^{-\delta}$ requires positive denominator $2 - \kappa p' > 0$ and integrability/regularity exponents:
   $$M \ge 2, \qquad M > \frac{2(p' - 2)}{2 - \kappa p'}, \qquad \delta > \frac{2}{M}.$$
   Cleared of denominators for rational parameters $p = n_p/d_p$, $\gamma = n_\gamma/d_\gamma$, $\kappa = n_\kappa/d_\kappa$, $M = n_M/d_M$, these constraints become exact integer polynomial inequalities verified without floating point.

3. **Small-Charge Cutoff & Signed Monotonicity (`eq:small_charge_cutoff`, Lemma `lem:Kato`):**
   Splitting $\mathrm{supp}\,\nu = \mfK_0 \sqcup \mfK_1$ at $a > 0$ with $\frac{3a^2}{4\pi} < \frac{\kappa}{2}$ isolates small charges supporting fourth-moment $L^4_t B^{-\kappa/2}_{4,4}$ chaos bounds, while monotonicity $(r_1 - r_2)(\alpha e^{\alpha r_1} - \alpha e^{\alpha r_2}) \ge 0$ holds identically for every $\alpha \in \mathbb{R}$ (and strictly whenever $\alpha \neq 0, r_1 \neq r_2$), driving Kato's $L^1$ contraction and exponential Orlicz bounds.

## Verification Artifacts

- **Zero-float exact-Q verifier:** `verify_exp_spde_l1_subcritical.py` (`python -W error`, pure `fractions.Fraction`, `CERT_SHA256` certified).
- **Zero-import Lean 4.36.0 library:** `lean/ExpSpdeL1Subcritical.lean` (`20` constructive `Init`-only theorems in `namespace ExpSpdeL1Subcritical`, `0 sorry`, `0 Classical.choice`, `0 Quot.sound`).
