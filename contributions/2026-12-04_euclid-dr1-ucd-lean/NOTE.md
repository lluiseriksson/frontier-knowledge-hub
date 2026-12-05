# Euclid DR1 Legacy Science on Ultracool Dwarfs: Search, Classify and Analyze L-, T- and Y-type Objects: Constructive Lean 4 Universal L/T/Y Spectral Census proving partitioning `tot` Euclid DR1 ultracool dwarfs into L-dwarfs `nL`, T-dwarfs `nT`, and coldest Y-dwarfs `1 <= nY` (`nL + nT + nY = tot`) satisfies `nL + nT < tot` and `tot - (nL + nT) = nY`.

- **Original Paper:** C. Dominguez-Tagle, S. Muñoz Torres, N. Sedighi et al., [arXiv:2611.35138](https://arxiv.org/abs/2611.35138)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a14c7fc8fc12f3f0`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_euclid_dr1_ucd.py`](src/verify_euclid_dr1_ucd.py), [`lean/EuclidDr1Ucd.lean`](lean/EuclidDr1Ucd.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

C. Dominguez-Tagle, S. Muñoz Torres, N. Sedighi et al. ([arXiv:2611.35138](https://arxiv.org/abs/2611.35138), *Euclid DR1 Legacy Science on Ultracool Dwarfs: Search, Classify and Analyze L-, T- and Y-type Objects*) study Euclid DR1 Legacy Science on Ultracool Dwarfs: Search, Classify and Analyze L-, T- and Y-type Objects.

## Our Verified Contribution

1. **Universal L/T/Y Spectral Census proving partitioning `tot` Euclid DR1 ultracool dwarfs into L-dwarfs `nL`, T-dwarfs `nT`, and coldest Y-dwarfs `1 <= nY` (`nL + nT + nY = tot`) satisfies `nL + nT < tot` and `tot - (nL + nT) = nY`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Euclid DR1 Ultracool-Dwarf L/T/Y Spectral-Class Tri-Partition Conservation) (Python `0/0/0`, `a14c7fc8fc12f3f0`):** exact-Q/integer verification.
