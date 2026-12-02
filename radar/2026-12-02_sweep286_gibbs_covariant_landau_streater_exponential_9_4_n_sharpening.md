# Sweep #286 — Gibbs-Preserving Covariant Maps: Author-Notifiable Exponential $(9/4)^n$ Robustness Sharpening (`arXiv:2612.02405`)

- **Date (UTC):** 2026-12-02T09:28:58Z
- **Original author:** Rhea Alexander ([arXiv:2612.02405](https://arxiv.org/abs/2612.02405))
- **Contribution:** `contributions/2026-12-02_gibbs-covariant-landau-streater-exponential-9-4-n-robustness-sharpening` (#266)
- **Key verified results (Python AST `0/0/0`, `SHA256-16: 36c5d1d352653660`; Lean 4.36.0 `5/5`, `0 Classical.choice`, `1` axiom-free):**
  - **Author-notifiable exponential $(9/4)^n$ widening of Theorem 1's robustness window:** exact spectrum $\{1, 1/4, 1/4\}$ of $B_1^T B_1$ proves exact $\kappa(\mathcal{Q}_0) = 1/2$ (vs $1/3$), and completed-square Sylvester Loewner bound $2(1+x)^2 B_x^T B_x \succeq x^2 I_3$ proves asymptotically sharp $\kappa(\mathcal{Q}_\Omega) \ge x/(\sqrt{2}(1+x))$, widening the admissible error window from $e^{-2\beta\Omega}/(4\cdot 729^n)$ to $e^{-2\beta\Omega}/(2(1+e^{-\beta\Omega})^2\cdot 324^n)$ (up to $18\cdot(9/4)^n$ as $x\to 0^+$ with exact Cauchy–Schwarz factor).
  - Exact polynomial certification of trace preservation, Bohr covariance, Gibbs preservation $\mathcal{Q}_\Omega(\tau_Q^\beta)=\tau_Q^\beta$, and $B_x B_x^{-1}=I_3$.
