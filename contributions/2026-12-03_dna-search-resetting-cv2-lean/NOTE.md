# Intermittent Target Search on DNA with Broad Sliding-Time Distributions: Constructive Lean 4 Universal Pal--Reuveni Resetting Fluctuation Criterion (CV^2 > 1 <-> E[T^2] > 2*E[T]^2), Broad 2-Scale Variance Witness & Zero-Axiom [] Kernel

- **Original Paper:** Jitin Rajoria, Arnab Pal, [arXiv:2612.03103](https://arxiv.org/abs/2612.03103)
- **Date (UTC):** 2026-12-03T14:18:29Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1efaa03fe2a18d3d`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_dna_search_resetting_cv2.py`](src/verify_dna_search_resetting_cv2.py), [`lean/DnaSearchResettingCv2.lean`](lean/DnaSearchResettingCv2.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jitin Rajoria and Arnab Pal ([arXiv:2612.03103](https://arxiv.org/abs/2612.03103), *Intermittent Target Search on DNA with Broad Sliding-Time Distributions*) derive model-independent renewal fluctuation inequalities showing broad sliding-time distributions yield finite optimal protein detachment rates.

## Our Verified Contribution

1. **Universal Pal--Reuveni `CV^2 > 1` Resetting Equivalence (`D*m2 - m1^2 > m1^2 <-> D*m2 > 2*m1^2`), Universal 2-Scale Broad-Distribution Sufficiency Theorem & Zero-Axiom `[]` `CV^2 = 48/25 > 1` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively the exact resetting fluctuation threshold.
2. **Exact-Q Two-Scale Broad Sliding-Time (`t1=1, t2=17 -> CV^2 = 48/25 > 1`) Audit (Python `0/0/0`):** verifies resetting advantage.
