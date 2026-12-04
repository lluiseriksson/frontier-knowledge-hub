# SGCT: Spherical GCN-Transformer for Acoustic Source Counting on Time series of Steered Response Functions: Constructive Lean 4 Universal count-error symmetry proving absolute acoustic-source counting error `(kTrue - kPred).natAbs` is identical for symmetric over- and under-counting (`(a - b).natAbs = (b - a).natAbs`)

- **Original Paper:** Bilal Onur Eskili, Huseyin Hacihabiboglu, [arXiv:2612.01279](https://arxiv.org/abs/2612.01279)
- **Date (UTC):** 2026-12-04T09:45:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f4996b52312b061e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sgct_acoustic_cnt.py`](src/verify_sgct_acoustic_cnt.py), [`lean/SgctAcousticCnt.lean`](lean/SgctAcousticCnt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Bilal Onur Eskili, Huseyin Hacihabiboglu ([arXiv:2612.01279](https://arxiv.org/abs/2612.01279), *SGCT: Spherical GCN-Transformer for Acoustic Source Counting on Time series of Steered Response Functions*) study SGCT: Spherical GCN-Transformer for Acoustic Source Counting on Time series of Steered Response Functions.

## Our Verified Contribution

1. **Universal count-error symmetry proving absolute acoustic-source counting error `(kTrue - kPred).natAbs` is identical for symmetric over- and under-counting (`(a - b).natAbs = (b - a).natAbs`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (SGCT Spherical Acoustic Source-Counting Error Symmetry) (Python `0/0/0`, `f4996b52312b061e`):** exact-Q/integer verification.
