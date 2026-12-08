# arXiv:2612.06354 — Infinite-Point Blow-Up Rates for the Critical 2D Zakharov–Kuznetsov Equation

- **Author:** Francisc Bozgan
- **arXiv:** `2612.06354`
- **Contribution ID:** `2026-12-08_critical_zk_infinite_blowup_rates`

## Formalized Results
Exact zero-float rational verification and 20 constructive `Init`-only zero-axiom Lean 4.36.0 theorems covering:
1. Exact physical power-law exponent map $A_* = \nu / (2\nu - 1)$ (`\nu > 1/2 \iff A_* > 1/2`), inverse $\nu = A_* / (2A_* - 1)$, and resonant threshold $\nu_* = 1/(3-c)$ where $A_* = 1/(c - 1)$ cancels the matching denominator.
2. Exact tail-matching algebraic identity (`eq:intro-tail-match`): $\kappa a_* (A_* - 1) = A_* [1 - (c - 1) A_*]$ and exact simplification $\kappa a_* + (c - 1) A_* = \frac{(2 - c) A_*}{A_* - 1}$ for $A_* \ne 1$, anchoring the conserved first integral (`eq:intro-first-integral`).
3. Reduced modulation system flux identity (`eq:flux-intro`): $\mathcal B = b + \kappa r$ satisfies $\frac{d}{ds}(\mathcal B/\lambda^2) = (2 - c) b^2/\lambda^2$, recovering the Martel-Merle-Raphaël gKdV conservation law at $c = 2$ and proving non-conservation for critical 2D ZK ($c < 2$).
4. Resonant $\nu = 1$ logarithmic tail balance $h(X) = \frac{2-c}{\kappa X}(1 + \log(X/x_0))$ and pure square-root endpoint obstruction ($h(X) \to -\frac{c-1}{\kappa} a \ne 0 \notin L^2(\mathbb R)$).
