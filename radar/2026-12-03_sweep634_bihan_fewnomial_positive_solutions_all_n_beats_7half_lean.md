# Sweep #634 — Polynomial Systems with C(n + k, n) Positive Solutions: Constructive Lean 4 All-n >= 3 Inductive Proof C(2n, n)^2 > 7^n, Pascal Positivity & Descartes Sharpness (`arXiv:2612.02674`)

- **Date (UTC):** 2026-12-03T04:38:56Z
- **Original author(s):** Frederic Bihan ([arXiv:2612.02674](https://arxiv.org/abs/2612.02674))
- **Contribution:** `contributions/2026-12-03_bihan-fewnomial-positive-solutions-all-n-beats-7half-lean` (#618)
- **Verification:** Python `0/0/0` (`1ed6313d4a1473a2`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Key verified results:**
  - **Unconditional All-`n >= 3` Inductive Proof `C(2n, n)^2 > 7^n` (Lean 4 `3/3`, `0 Classical.choice`):** proves Pascal symmetry, central-binomial recursion, and Bihan's exact improvement `C(2n, n) > 7^{n/2}` for EVERY `n >= 3` (sharp against `n = 2`).
  - **Alternating-Sign Vandermonde & Descartes Audit (`0/0/0`):** verifies exact alternating-sign Vandermonde determinants, 100 Pascal identities, and univariate Descartes sharpness.
