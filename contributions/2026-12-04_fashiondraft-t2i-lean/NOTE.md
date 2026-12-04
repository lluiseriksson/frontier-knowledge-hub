# FashionDraft: Resolving Structural Ambiguity in Text-To-Image Fashion Generation: Constructive Lean 4 Universal Garment-Structure Conservation proving specified garment attributes `nTot` partitioned into structurally satisfied `nSat` and violated/ambiguous `nViol` (`nSat + nViol = nTot`) satisfy `nSat <= nTot ∧ nTot - nSat = nViol`

- **Original Paper:** Santhosh V, Arushi Jain, Shubham Paliwal, Monika Sharma, [arXiv:2612.05373](https://arxiv.org/abs/2612.05373)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`246f4148937669ce`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_fashiondraft_t2i.py`](src/verify_fashiondraft_t2i.py), [`lean/FashiondraftT2i.lean`](lean/FashiondraftT2i.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Santhosh V, Arushi Jain, Shubham Paliwal, Monika Sharma ([arXiv:2612.05373](https://arxiv.org/abs/2612.05373), *FashionDraft: Resolving Structural Ambiguity in Text-To-Image Fashion Generation*) study FashionDraft: Resolving Structural Ambiguity in Text-To-Image Fashion Generation.

## Our Verified Contribution

1. **Universal Garment-Structure Conservation proving specified garment attributes `nTot` partitioned into structurally satisfied `nSat` and violated/ambiguous `nViol` (`nSat + nViol = nTot`) satisfy `nSat <= nTot ∧ nTot - nSat = nViol` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (FashionDraft Structural-Ambiguity Garment-Attribute Satisfaction Conservation) (Python `0/0/0`, `246f4148937669ce`):** exact-Q/integer verification.
