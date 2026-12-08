# Research Pack: arXiv:2612.11113 (`GeneralizedFreudStringRecurrence`)

- **Paper:** `arXiv:2612.11113` (`math.CA`)
- **Title:** On the asymptotic expansion of the recurrence coefficients for generalized Freud weights
- **Authors:** Peter A. Clarkson, Assil Fradi, Kerstin Jordaan
- **Sweep / Cycle:** `SW=19937` / `Cycle #1930` / `OPP-2026-12-08-19967`

## Summary of Exact-Q & Constructive Lean Content
We formalize the exact discrete string-equation and parity structure of the recurrence coefficients $\beta_n(t; \lambda)$ for the generalized Freud weight $w(x; t, \lambda) = |x|^{2\lambda + 1} e^{-x^4 + t x^2}$ ($\lambda > -1$): the parity indicator $\Delta_n = \frac{1}{2}[1 - (-1)^n] \in \{0, 1\}$, exact rational propagation of $\beta_n$ via $\beta_n(\beta_{n-1} + \beta_n + \beta_{n+1} - \frac{t}{2}) = \frac{1}{4}[n + (2\lambda + 1)\Delta_n]$ with positivity $n + (2\lambda + 1)\Delta_n > 0$ for all $n \ge 1$ when $2\lambda + 1 > -1$ (i.e. $\lambda > -1$), and the symmetric case $4 \beta_n(\beta_{n-1} + \beta_n + \beta_{n+1}) = n$ at $(t, \lambda) = (0, -\frac{1}{2})$ in pure-stdlib `Fraction` Python and 20 constructive `Init`-only Lean 4.36.0 theorems.

## Files
- `verify_generalized_freud_string_recurrence.py` — Pure-stdlib zero-float exact rational verifier.
- `lean/GeneralizedFreudStringRecurrence.lean` — 20 constructive `Init`-only theorems verified under `-DwarningAsError=true` with `AuditAxioms`.
