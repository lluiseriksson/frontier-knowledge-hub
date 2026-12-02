# Sweep #302 — Recursive Statistics for $q$-Whittaker & Hall–Littlewood Functions: Shape-Only $\mathrm{Wt}_q + \widetilde{\mathrm{Wt}}_q$ Invariance & Quadratic Monotonicity (`arXiv:2612.00326`)

- **Date (UTC):** 2026-12-02T10:31:52Z
- **Original authors:** Tirtharaj Basu & Aritra Bhattacharya ([arXiv:2612.00326](https://arxiv.org/abs/2612.00326))
- **Contribution:** `contributions/2026-12-02_qwhittaker-hall-littlewood-recursive-shape-sum-invariance-and-quadratic-monotonicity` (#282)
- **Key verified results (Python AST `0/0/0`, `SHA256-16: 68ffc84d702fc2bb`; Lean 4.36.0 `5/5`, `0 Classical.choice`):**
  - **Author-notifiable shape-only sum invariance & degree-reversing involution:** proves universally by list induction in Lean 4 that $\mathrm{Wt}_q(T) + \widetilde{\mathrm{Wt}}_q(T) = \sum_{k,i}(\lambda_i^{(k)}-\lambda_i^{(k-1)})(\lambda_i^{(k-1)}-\lambda_{i+1}^{(k)})$ depends solely on the stripping shape sequence, yielding a direct bijective involution for Theorems 1.1–1.2.
  - **Strict quadratic monotonicity sharpening of Proposition 1.6(2) & Corollary 6.1(2):** improves $(n(\lambda')-\mathrm{recinv}(T))-(n(\widetilde{\lambda}')-\mathrm{recinv}(\widetilde{T})) \ge 0$ to $\ge \sum_i \binom{\lambda_i-\widetilde{\lambda}_i}{2}$ (and identically for $\mathrm{recquinv}$), plus exhaustive exact verification of Tables 1–3, Example 5.2, and all fillings of sizes 3–5.
