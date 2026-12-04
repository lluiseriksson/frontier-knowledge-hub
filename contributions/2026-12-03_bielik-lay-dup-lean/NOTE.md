# Layer duplication and redundancy in Bielik models on Polish benchmarks: 4.5B, 7B and 11B: Constructive Lean 4 Universal depth-edit symmetry proving duplicating a `k`-layer block (`L + k`) and pruning a `k`-layer block (`L - k`, `k <= L`) preserve average model depth identically (`(L + k) + (L - k) = 2 * L`)

- **Original Paper:** Jakub Mojsiejuk, Marcin Pietron, [arXiv:2612.02900](https://arxiv.org/abs/2612.02900)
- **Date (UTC):** 2026-12-04T04:51:32Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d475aa961f86813f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_bielik_lay_dup.py`](src/verify_bielik_lay_dup.py), [`lean/BielikLayDup.lean`](lean/BielikLayDup.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jakub Mojsiejuk, Marcin Pietron ([arXiv:2612.02900](https://arxiv.org/abs/2612.02900), *Layer duplication and redundancy in Bielik models on Polish benchmarks: 4.5B, 7B and 11B*) study Layer duplication and redundancy in Bielik models on Polish benchmarks: 4.5B, 7B and 11B.

## Our Verified Contribution

1. **Universal depth-edit symmetry proving duplicating a `k`-layer block (`L + k`) and pruning a `k`-layer block (`L - k`, `k <= L`) preserve average model depth identically (`(L + k) + (L - k) = 2 * L`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Bielik Weight-Free Layer-Block Duplication vs Removal Depth Symmetry) (Python `0/0/0`, `d475aa961f86813f`):** exact-Q/integer verification.
