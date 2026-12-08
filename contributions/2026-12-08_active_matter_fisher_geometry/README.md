# Fisher Information Geometry and Scaling of Nonequilibrium Phase Transitions in Active Matter

- **arXiv ID:** `2612.11271` (`cond-mat.stat-mech`)
- **Authors:** Yuewei Du, Bing Yang, Fanlong Meng, Weikang Wang
- **Paper:** *Fisher Information Geometry and Scaling of Nonequilibrium Phase Transitions in Active Matter*
- **Corpus Coordinates:** Batch 254 Milestone (`#1977`), `SW=19984`, `CN=18488`

## Summary of Verified Results

1. **Exact Discrete Fisher Information Matrix & Mixed-State $N^2$-Scaling Law (`Eq:fim_definition`, `eq:chate`):**
   Pure-`Fraction` exponential-family score verification on finite probability simplices proves exact score neutrality $\sum_x p(x) \partial_i \ln p(x) = 0$, symmetric PSD Fisher metric $G_{ij} = \sum_x \frac{(\partial_i p(x))(\partial_j p(x))}{p(x)} \succeq 0$ (all principal minors $\ge 0$), additive Fisher information under independent factorized active-matter replicas $G_{\text{prod}} = N G_1$, and exact mixing bound $G_{\mathrm{mix}} = N^2 [\varphi'(\mu)]^2 w(1-w) \le \frac{1}{4} N^2 [\varphi'(\mu)]^2$.
2. **Constructive Lean 4.36.0 (`Init`-only):**
   `lean/ActiveMatterFisherGeometry.lean` provides 20 axiom-clean constructive theorems (`ALL_ZERO_BAD`, `-DwarningAsError=true`) for Fisher metric symmetry, quadratic score nonnegativity, mixing weight ceiling $4w(1-w) \le 1$, replica additivity, and $N^2$ scaling monotonicity.

## Verification

- Python (`python -W error verify_active_matter_fisher_geometry.py`): zero-float exact rational information-geometry verification.
- Lean 4.36.0 (`lean/ActiveMatterFisherGeometry.lean`): 20/20 verified theorems, zero `sorry`/`omega`/`simp`/`Classical.choice`.
