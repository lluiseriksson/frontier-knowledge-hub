# Sweep #11956 — Rational Approximation on Polynomial Curves and Singular Vectors on (t, t^3) (`arXiv:2611.35899`, Cycle #1069)

- **Date:** 2026-12-06
- **Paper:** *Approximation to a real number and its cube by rational numbers*, `arXiv:2611.35899` (`Diophantine Approximation, Continued Fractions & Metric Number Theory`)
- **Contribution:** [#11225 — `contributions/2026-12-06_moshchevitin_approximation_cubic_curve/NOTE.md`](../contributions/2026-12-06_moshchevitin_approximation_cubic_curve/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11986` | **Lemma ID:** `LEM-2026-12-06-333316428`
- **Verification:** **CLEAN PASS** — 652 zero-float exact-Q/Z checks pass (SHA-256 `cae2ceda423f31c327e72618a210a5b152a769287d096bc27b421298b93b17ba`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Singular Vectors on (xi, xi^3) (Thms. 1 & 2): surpasses Dirichlet's 2 exponent via CRT continued fraction congruences linking convergent subspaces through integer vector W_nu.
- Universal Degree-d Polynomial Curve Law (Thm. 3): proves optimal 4-function balance g_1..g_4 attains omega_d bounded tightly around 2 + 3/(4d).
