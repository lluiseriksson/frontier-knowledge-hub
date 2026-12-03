# A Simple Bootstrap for Constant-Factor Approximation of the Discrete Frechet Distance: Constructive Lean 4 Universal Exponent Strict Descent (3/2 < e(r+1) < e(r)) & Closed-Form 2^(r+1)-1 Recurrence

- **Original Paper:** Matthew J. Katz, [arXiv:2612.01803](https://arxiv.org/abs/2612.01803)
- **Date (UTC):** 2026-12-03T17:02:03Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ff26f82f053baa25`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_frechet_bootstrap_katz.py`](src/verify_frechet_bootstrap_katz.py), [`lean/FrechetBootstrapKatz.lean`](lean/FrechetBootstrapKatz.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Matthew J. Katz ([arXiv:2612.01803](https://arxiv.org/abs/2612.01803), *A Simple Bootstrap for Constant-Factor Approximation of the Discrete Frechet Distance*) give a deterministic hierarchy of (2^(r+1)-1+eps)-approximations in O~(n^(3/2 + 1/(4r+2))) time (including 7-approx in O~(n^(8/5))).

## Our Verified Contribution

1. **Universal Exponent Strict Descent (3/2 < e(r+1) < e(r)) & Closed-Form 2^(r+1)-1 Recurrence (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Bootstrap Exponent & Approx-Factor Audit (Python `0/0/0`, `ff26f82f053baa25`):** exact-Q/integer verification.
