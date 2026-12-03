# Online DMD in TQ Form (Updating & Downdating Rank-Revealing Truncation): Constructive Lean 4 Universal 2x2 Givens QR/TQ Zeroing & Norm Preservation, Gram Inner-Product Invariance & Zero-Axiom [] Snapshot Kernel

- **Original Paper:** Ela Dimoti, Zlatko Drmac, [arXiv:2612.04071](https://arxiv.org/abs/2612.04071)
- **Date (UTC):** 2026-12-03T11:43:35Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1316eb25db2c18c1`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_online_dmd_tq_givens.py`](src/verify_online_dmd_tq_givens.py), [`lean/OnlineDMDTQGivens.lean`](lean/OnlineDMDTQGivens.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ela Dimoti and Zlatko Drmac ([arXiv:2612.04071](https://arxiv.org/abs/2612.04071), *Online DMD in the TQ Form: Updating and Downdating Rank-Revealing Truncation Without the Loss of Structure*) formulate structure-preserving online Dynamic Mode Decomposition updates and downdates in TQ factorized form.

## Our Verified Contribution

1. **Universal 2x2 Givens QR/TQ Zeroing & Column-Norm Preservation, Universal Gram Inner-Product Invariance `<G x, G y> = r^2 <x, y>` & Zero-Axiom `[]` Snapshot Frobenius Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact orthogonal zeroing and inner-product/norm conservation for arbitrary cleared Givens rotations.
2. **3-Pythagorean Givens Zeroing, 2x3 Snapshot TQ Gram/Frobenius Invariance & Orthogonal Similarity Spectrum Audit (Python `0/0/0`):** certifies exact preservation of `X^T X`, `||X||_F^2 = 104`, and Rayleigh-Ritz trace/determinant.
