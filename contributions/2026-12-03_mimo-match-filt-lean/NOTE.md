# A Matched Filter Representation for Environment-Aware MIMO Channel Estimation: Constructive Lean 4 Universal subcarrier noise monotonicity proving suppressing per-pilot noise variance (`nMf <= nLs`) via matched filtering bounds aggregate noise across all `K` MIMO pilot observations (`K * nMf <= K * nLs`)

- **Original Paper:** Md. Farhan Shadiq, Md Tawheedul Islam Bhuian, Kyoung-Don Kang, [arXiv:2612.03108](https://arxiv.org/abs/2612.03108)
- **Date (UTC):** 2026-12-04T04:51:22Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`86952f43bc9fbbaf`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mimo_match_filt.py`](src/verify_mimo_match_filt.py), [`lean/MimoMatchFilt.lean`](lean/MimoMatchFilt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Md. Farhan Shadiq, Md Tawheedul Islam Bhuian, Kyoung-Don Kang ([arXiv:2612.03108](https://arxiv.org/abs/2612.03108), *A Matched Filter Representation for Environment-Aware MIMO Channel Estimation*) study A Matched Filter Representation for Environment-Aware MIMO Channel Estimation.

## Our Verified Contribution

1. **Universal subcarrier noise monotonicity proving suppressing per-pilot noise variance (`nMf <= nLs`) via matched filtering bounds aggregate noise across all `K` MIMO pilot observations (`K * nMf <= K * nLs`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (MIMO Matched-Filter Pilot Noise-Amplification Suppression Bound) (Python `0/0/0`, `86952f43bc9fbbaf`):** exact-Q/integer verification.
