# LiteCa: Memory-Efficient Feature Caching for Diffusion Acceleration: Constructive Lean 4 Universal Diffusion-Cache Acceleration proving computing full features on `kComp < T` steps and reusing cached activations (`cCa < cFl`) on `T - kComp` steps strictly lowers total denoising cost `kComp * cFl + (T - kComp) * cCa < T * cFl`

- **Original Paper:** Mian-Heng Shan, Cheng-De Fan, Cheng-Yu Yang, Cheng-Kuan Lin, Yu-Chee Tseng, Yu-Lun Liu, [arXiv:2612.06318](https://arxiv.org/abs/2612.06318)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`df2eb133636ce556`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_liteca_diff_ca.py`](src/verify_liteca_diff_ca.py), [`lean/LitecaDiffCa.lean`](lean/LitecaDiffCa.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mian-Heng Shan, Cheng-De Fan, Cheng-Yu Yang, Cheng-Kuan Lin, Yu-Chee Tseng, Yu-Lun Liu ([arXiv:2612.06318](https://arxiv.org/abs/2612.06318), *LiteCa: Memory-Efficient Feature Caching for Diffusion Acceleration*) study LiteCa: Memory-Efficient Feature Caching for Diffusion Acceleration.

## Our Verified Contribution

1. **Universal Diffusion-Cache Acceleration proving computing full features on `kComp < T` steps and reusing cached activations (`cCa < cFl`) on `T - kComp` steps strictly lowers total denoising cost `kComp * cFl + (T - kComp) * cCa < T * cFl` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (LiteCa Diffusion Feature-Caching Trajectory Compute-Savings Identity) (Python `0/0/0`, `df2eb133636ce556`):** exact-Q/integer verification.
