# FlashRetrieve: Ultrafast and High-Throughput Sparse Retrieval using GPU Acceleration: Constructive Lean 4 Universal block-max pruning soundness theorem (`s ≤ bmax`, `bmax < tau`)

- **Original Paper:** Sean MacAvaney, Maik Fröbe, Ferdinand Schlatt, Antonio Mallia, Benno Stein, Nicola Tonellotto, [arXiv:2612.04332](https://arxiv.org/abs/2612.04332)
- **Date (UTC):** 2026-12-04T02:33:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5f43d18a382f69e1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_flashret_prune.py`](src/verify_flashret_prune.py), [`lean/FlashretPrune.lean`](lean/FlashretPrune.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sean MacAvaney, Maik Fröbe, Ferdinand Schlatt, Antonio Mallia, Benno Stein, Nicola Tonellotto ([arXiv:2612.04332](https://arxiv.org/abs/2612.04332), *FlashRetrieve: Ultrafast and High-Throughput Sparse Retrieval using GPU Acceleration*) study FlashRetrieve: Ultrafast and High-Throughput Sparse Retrieval using GPU Acceleration.

## Our Verified Contribution

1. **Universal block-max pruning soundness theorem (`s ≤ bmax`, `bmax < tau`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (`FlashRetrieve` GPU Block-Max Sparse Retrieval: Exact Top-`k` Pruning Soundness) (Python `0/0/0`, `5f43d18a382f69e1`):** exact-Q/integer verification.
