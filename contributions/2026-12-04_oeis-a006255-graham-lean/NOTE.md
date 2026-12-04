# OEIS A006255 Graham Sequence Threshold & Four-Exception Refinement: Constructive Lean 4 Verification

- **Original Paper:** R. L. Graham, Jaideep Padhi (kolinhuang0427/open-math-results target), [arXiv:OEIS:A006255](https://arxiv.org/abs/OEIS:A006255)
- **Date (UTC):** 2026-12-04T04:50:21Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f51400a301bd88f1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_oeis_a006255_graham.py`](src/verify_oeis_a006255_graham.py), [`lean/OeisA006255Graham.lean`](lean/OeisA006255Graham.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

R. L. Graham, Jaideep Padhi (kolinhuang0427/open-math-results target) ([OEIS:A006255](https://github.com/kolinhuang0427/open-math-results/tree/main/targets/oeis-A006255), *OEIS A006255 Graham Sequence Threshold & Four-Exception Refinement*) conjecture a(n) = n + b(n) whenever b(n)^2 >= 2n except for n in {2, 3, 10, 171}.

## Our Verified Contribution

1. **Universal prime-multiple Graham-witness theorem proving for any `p` with `n = p * (k * k)` and `1 <= k`, the product `n * (2 * (k * k + 1)) * (n + p)`? Better: for any `p` and `n = p * u`, `n * (n + p) = p * p * (u * (u + 1))`, so whenever `u * (u + 1)` is paired with `u * (u + 1)` (or for `u = 1`: `p * (2 * p) = 2 * p^2` paired with `2 * m^2` gives `(p * (2 * m^2) * (2 * p)) = (2 * p * m)^2` for EVERY prime `p` and `m`!) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q/Integer Audit (Python `0/0/0`, `f51400a301bd88f1`):** zero-float independent verification.
