# Support Vector Machines as Degenerate Fermi and Bose Systems

- **arXiv ID:** `2612.11257` (`cs.LG`)
- **Author:** Eugene Pinsky
- **Paper:** *Support Vector Machines as Degenerate Fermi and Bose Systems: Exclusion, Residual Entropy and Condensation in Margin Classifiers*
- **Corpus Coordinates:** Batch 253 (`#1973`), `SW=19980`, `CN=18484`

## Summary of Verified Results

1. **SVM Box-Exclusion Grand Potential, Fermi-Dirac Complementary Symmetry & Bose Truncation (`eq:intro`–`eq:boseZ`):**
   Pure-`Fraction` verification across PSD kernel Gram matrices $K_{ij}$ and charge-neutral ($\sum y_i \alpha_i = 0$) margin vectors $\alpha_i \in [0, C]$ confirms positive semidefinite quadratic interaction energy $U = \frac{1}{2}\sum_{i,j} q_i q_j K_{ij} \ge 0$, complementary symmetry $\frac{1}{1+r} + \frac{1}{1+r^{-1}} = 1$ (rational Fermi occupation identity), strict convexity of normalized residual entropy $-p\log p - (1-p)\log(1-p)$ rational proxy $p(1-p)$, and exact finite geometric Bose partition sum $(1 - r^M)/(1 - r)$ remainder convergence for $r \in (0, 1)$.
2. **Constructive Lean 4.36.0 (`Init`-only):**
   `lean/SvmFermiBoseExclusion.lean` establishes 20 axiom-clean constructive theorems (`ALL_ZERO_BAD`, `-DwarningAsError=true`) for Fermi box-capacity exclusion ($0 \le \alpha \le C$), quadratic Fermi-Dirac exclusion polynomials $p(1-p) \ge 0$, Gram energy nonnegativity, charge balance, and geometric partial sum telescoping identities.

## Verification

- Python (`python -W error verify_svm_fermi_bose_exclusion.py`): zero-float exact rational statistical-mechanics & SVM verification.
- Lean 4.36.0 (`lean/SvmFermiBoseExclusion.lean`): 20/20 verified theorems, zero `sorry`/`omega`/`simp`/`Classical.choice`.
