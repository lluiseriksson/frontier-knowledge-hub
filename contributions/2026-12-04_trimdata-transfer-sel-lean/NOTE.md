# TrimData: Transfer-Aware Multimodal Data Selection: Constructive Lean 4 Universal Multimodal Data-Pruning Cardinality Bound proving strictly positive pruned volume `gain >= 1` with `nTrim + gain = nFull` guarantees `nTrim < nFull`

- **Original Paper:** Luyang Zhang, Jialu Wang, [arXiv:2612.00496](https://arxiv.org/abs/2612.00496)
- **Date (UTC):** 2026-12-04T12:06:03Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8210653a32ee9021`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_trimdata_transfer_sel.py`](src/verify_trimdata_transfer_sel.py), [`lean/TrimdataTransferSel.lean`](lean/TrimdataTransferSel.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Luyang Zhang, Jialu Wang ([arXiv:2612.00496](https://arxiv.org/abs/2612.00496), *TrimData: Transfer-Aware Multimodal Data Selection*) study TrimData: Transfer-Aware Multimodal Data Selection.

## Our Verified Contribution

1. **Universal Multimodal Data-Pruning Cardinality Bound proving strictly positive pruned volume `gain >= 1` with `nTrim + gain = nFull` guarantees `nTrim < nFull` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (TrimData Transfer-Aware Multimodal Data Pruning Bound) (Python `0/0/0`, `8210653a32ee9021`):** exact-Q/integer verification.
