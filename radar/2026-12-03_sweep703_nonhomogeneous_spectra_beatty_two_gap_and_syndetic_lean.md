# Sweep #703 — Dynamically Large Sets Under Non-Homogeneous Spectra Phi_{alpha,gamma}(n) = floor(alpha*n + gamma): Constructive Lean 4 Two-Gap Injectivity, Syndetic Gap Bound & Exact Beatty Partitions (`arXiv:2612.04005`)

- **Date (UTC):** 2026-12-03T05:43:59Z
- **Original author(s):** Arpita Ghosh ([arXiv:2612.04005](https://arxiv.org/abs/2612.04005))
- **Contribution:** `contributions/2026-12-03_nonhomogeneous-spectra-beatty-two-gap-and-syndetic-lean` (#685)
- **Verification:** Python `0/0/0` (`befcf7c4ccaed973`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Key verified results:**
  - **Universal Two-Gap Injectivity & Syndetic Gap Transfer for `floor((p*n + r)/q)` (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves `p/q <= Phi(n+1) - Phi(n) <= p/q + 1` and `Phi(n+B) - Phi(n) <= (p*B)/q + 1`.
  - **24-Pair Spectrum & 500-Integer `isqrt` Beatty Partition Audit (`0/0/0`):** verifies Golden and `sqrt(2)` Beatty partitions of `{1..500}` with zero floats.
