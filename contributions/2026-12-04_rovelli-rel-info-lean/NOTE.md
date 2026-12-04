# Relative Information at the Foundation of Physics: Constructive Lean 4 Verification

- **Original Paper:** Carlo Rovelli, [arXiv:1311.0054](https://arxiv.org/abs/1311.0054)
- **Date (UTC):** 2026-12-04T04:50:22Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7bb4cb54dd040a29`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rovelli_rel_info.py`](src/verify_rovelli_rel_info.py), [`lean/RovelliRelInfo.lean`](lean/RovelliRelInfo.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Carlo Rovelli ([1311.0054](https://arxiv.org/abs/1311.0054), *Relative Information at the Foundation of Physics*) propose Shannon's relative information between physical systems as a foundation for statistical and quantum mechanics.

## Our Verified Contribution

1. **Universal relative-information theorem proving Shannon mutual/relative information `I(A;B) = H_A + H_B - H_AB` is strictly symmetric (`I(A;B) = I(B;A)`) and vanishes IFF systems `A` and `B` are statistically independent (`H_AB = H_A + H_B`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q/Integer Audit (Python `0/0/0`, `7bb4cb54dd040a29`):** zero-float independent verification.
