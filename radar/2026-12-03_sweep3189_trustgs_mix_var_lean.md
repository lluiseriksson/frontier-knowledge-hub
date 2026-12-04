# Sweep #3189 — TrustGS: Trustworthy 3D Gaussian Splatting via Uncertainty-Modulated Rendering: Constructive Lean 4 Universal weighted ensemble-variance identity proving for any unnormalized ray weights `(w1, w2)` and Gaussian color hypotheses `(c1, c2)`, the cleared-denominator mixture variance `(w1 + w2) * (w1 * c1^2 + w2 * c2^2) - (w1 * c1 + w2 * c2)^2` equals exact pairwise disagreement `w1 * w2 * (c1 - c2)^2` (`arXiv:2612.03164`)

- **Date (UTC):** 2026-12-04T04:51:19Z
- **Original author(s):** Teng Wang, Teng Yan, Zhiyuan Huang, Zhaoyu Yang, Zhenchao Qi, Bingzhuo Zhong ([arXiv:2612.03164](https://arxiv.org/abs/2612.03164))
- **Contribution:** `contributions/2026-12-03_trustgs-mix-var-lean` (#3098)
- **Verification:** Python `0/0/0` (`89f80cacb7224d85`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal weighted ensemble-variance identity proving for any unnormalized ray weights `(w1, w2)` and Gaussian color hypotheses `(c1, c2)`, the cleared-denominator mixture variance `(w1 + w2) * (w1 * c1^2 + w2 * c2^2) - (w1 * c1 + w2 * c2)^2` equals exact pairwise disagreement `w1 * w2 * (c1 - c2)^2` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (TrustGS Per-Ray Alpha-Compositing Mixture Variance Algebraic Identity) (`0/0/0`):** exact arithmetic audit (`89f80cacb7224d85`).
