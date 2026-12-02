# Sweep #299 — Trace Distance as the Unique Extension of Total Variation Distance: $c = 1$ Sharpness, Exact Qubit $T_{\max}$ Phase Transition, and Endpoint-Only Steps (`arXiv:2612.00150`)

- **Date (UTC):** 2026-12-02T10:31:51Z
- **Original author:** Bartosz Regula ([arXiv:2612.00150](https://arxiv.org/abs/2612.00150))
- **Contribution:** `contributions/2026-12-02_trace-distance-unique-extension-c1-sharpness-qubit-phase-transition-and-endpoint-steps` (#279)
- **Key verified results (Python AST `0/0/0`, `SHA256-16: 865921b3a9a302d8`; Lean 4.36.0 `5/5`, `0 Classical.choice`):**
  - **Author-notifiable $c = 1$ sharpness theorem:** for every $c > 1$, $T^{(c)} = \min(T_{\max}, c\,T_{\min})$ reduces to TV on commuting states, obeys full CPTP data processing and the $c$-quasi-triangle inequality, yet strictly exceeds trace distance whenever $T_{\max} > T_{\min} > 0$.
  - **Exact qubit closed form & non-commuting collapse ball:** explicit zero-gap primal-dual SDP certificates prove $T_{\max} - T_{\min} = (u+v-1)^2/(2(1-u))$ for $u+v > 1$ and $T_{\max} = T_{\min}$ identically for $u+v \le 1$ (every non-commuting pair with Bloch radius $r \le 1/\sqrt{2}$!), while $T_{\max}$ violates every $c$-quasi-triangle inequality with unbounded ratio $\to \infty$; plus endpoint-only step-count sharpening $\rho_{n-1} - \frac{1}{n}(\rho-\sigma)_+ = \sigma - \frac{1}{n}(\rho-\sigma)_-$.
