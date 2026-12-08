# Rough Feynman-Kac Probability Density via Malliavin Calculus (arXiv:2612.08064)

- **Source:** arXiv:2612.08064 (*Probability density with respect to Lebesgue measure for the solution of the rough Feynman-Kac equation with Brownian input via Malliavin calculus*)
- **Python verifier:** [verify_rough_feynman_kac_malliavin_density.py](verify_rough_feynman_kac_malliavin_density.py) (pure stdlib, zero floats)
- **Lean 4.36.0 module:** [RoughFeynmanKacMalliavinDensity.lean](lean/RoughFeynmanKacMalliavinDensity.lean) (20 Init-only theorems, `ALL_ZERO_BAD` axioms)

## Mathematical Summary

1. Existence of a Lebesgue probability density (`thm:densite-feynman-kac`) under augmented drift spanning $\mathrm{Span}\{\bar\beta_j(\bar x) : j=1\dots n\} = \mathbb{R}^{d+1}$ (forcing $n \ge d+1$) and uniform-sign potential $g \ge c_0 > 0$ or $g \le -c_0 < 0$.
2. Exact rational verification of augmented Malliavin covariance matrix full rank $d+1$, Chen level-2 time-area additivity, and super-additivity of $p$-variation controls $\omega(u, v) = (v - u)^p$.
3. Formalizes augmented span dimension bounds, driver extension $1 + m + n$, Chen level-2 area identity, $p \in \{2,3\}$ control super-additivity, and rough Gronwall remainder bounds across 20 Init-only Lean 4.36.0 theorems.
