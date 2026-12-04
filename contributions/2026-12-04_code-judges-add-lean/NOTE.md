# What Do Code Judges Add Beyond Public Tests and Generator Priors?: Constructive Lean 4 Universal Public-vs-Hidden Test Decomposition proving candidate programs passing public tests `nPub = nTrue + nFalsePub` inside total samples `nPub + nPubFail = nTot` enforce `nTrue + nFalsePub + nPubFail = nTot ∧ nTrue <= nPub`

- **Original Paper:** Taleb Alhajji, Yonghong He, [arXiv:2612.05399](https://arxiv.org/abs/2612.05399)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fab52231b141c7e1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_code_judges_add.py`](src/verify_code_judges_add.py), [`lean/CodeJudgesAdd.lean`](lean/CodeJudgesAdd.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Taleb Alhajji, Yonghong He ([arXiv:2612.05399](https://arxiv.org/abs/2612.05399), *What Do Code Judges Add Beyond Public Tests and Generator Priors?*) study What Do Code Judges Add Beyond Public Tests and Generator Priors?.

## Our Verified Contribution

1. **Universal Public-vs-Hidden Test Decomposition proving candidate programs passing public tests `nPub = nTrue + nFalsePub` inside total samples `nPub + nPubFail = nTot` enforce `nTrue + nFalsePub + nPubFail = nTot ∧ nTrue <= nPub` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Code-Judge Discrimination Over Public-Test Passers Decomposition) (Python `0/0/0`, `fab52231b141c7e1`):** exact-Q/integer verification.
