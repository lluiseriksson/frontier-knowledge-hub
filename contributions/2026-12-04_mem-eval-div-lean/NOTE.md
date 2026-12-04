# Diversity Is Measured, Not Assumed: Generating Memory Evaluations from Real Order Histories: Constructive Lean 4 Universal Measured-Diversity Cardinality Bound proving partitioning generated evaluation items `nTot` into distinct memory categories `nUniq` and duplicate repeats `nDup` (`nUniq + nDup = nTot`) enforces `nUniq <= nTot` and strictly lowers diversity `nUniq < nTot` whenever `1 <= nDup`

- **Original Paper:** Mario Michael Krell, Ellen Ma, Sebastian Zuba, Marcus Yearwood, [arXiv:2612.04967](https://arxiv.org/abs/2612.04967)
- **Date (UTC):** 2026-12-04T18:59:50Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0ad9d7a68bba5a9d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mem_eval_div.py`](src/verify_mem_eval_div.py), [`lean/MemEvalDiv.lean`](lean/MemEvalDiv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mario Michael Krell, Ellen Ma, Sebastian Zuba, Marcus Yearwood ([arXiv:2612.04967](https://arxiv.org/abs/2612.04967), *Diversity Is Measured, Not Assumed: Generating Memory Evaluations from Real Order Histories*) study Diversity Is Measured, Not Assumed: Generating Memory Evaluations from Real Order Histories.

## Our Verified Contribution

1. **Universal Measured-Diversity Cardinality Bound proving partitioning generated evaluation items `nTot` into distinct memory categories `nUniq` and duplicate repeats `nDup` (`nUniq + nDup = nTot`) enforces `nUniq <= nTot` and strictly lowers diversity `nUniq < nTot` whenever `1 <= nDup` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Order-History Memory-Evaluation Diversity Cardinality Conservation) (Python `0/0/0`, `0ad9d7a68bba5a9d`):** exact-Q/integer verification.
