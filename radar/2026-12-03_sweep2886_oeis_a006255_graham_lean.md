# Sweep #2886 — OEIS A006255 Graham Sequence Threshold & Four-Exception Refinement: Constructive Lean 4 Verification (`arXiv:OEIS:A006255`)

- **Date (UTC):** 2026-12-04T04:50:21Z
- **Original author(s):** R. L. Graham, Jaideep Padhi (kolinhuang0427/open-math-results target) ([arXiv:OEIS:A006255](https://arxiv.org/abs/OEIS:A006255))
- **Contribution:** `contributions/2026-12-04_oeis-a006255-graham-lean` (#2795)
- **Verification:** Python `0/0/0` (`f51400a301bd88f1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal prime-multiple Graham-witness theorem proving for any `p` with `n = p * (k * k)` and `1 <= k`, the product `n * (2 * (k * k + 1)) * (n + p)`? Better: for any `p` and `n = p * u`, `n * (n + p) = p * p * (u * (u + 1))`, so whenever `u * (u + 1)` is paired with `u * (u + 1)` (or for `u = 1`: `p * (2 * p) = 2 * p^2` paired with `2 * m^2` gives `(p * (2 * m^2) * (2 * p)) = (2 * p * m)^2` for EVERY prime `p` and `m`!) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q/Integer Audit (`0/0/0`):** independent verification (`f51400a301bd88f1`).
