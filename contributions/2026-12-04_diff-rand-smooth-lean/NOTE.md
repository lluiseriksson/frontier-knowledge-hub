# Improving Randomized Smoothing Certificates Through Guiding Diffusion-based Denoisers: Constructive Lean 4 Universal Certified-Radius Improvement proving strictly larger guided-diffusion smoothing radius `rBase < rGuid` guarantees positive robustness gain `1 <= rGuid - rBase` with exact decomposition `rBase + (rGuid - rBase) = rGuid`

- **Original Paper:** Gabriel Victorino Cardoso, Sylvain Le Corff (LPSM (UMR\_8001), SU, SCAI), Rafael Pinot (SU, LPSM (UMR\_8001), SCAI), [arXiv:2612.05402](https://arxiv.org/abs/2612.05402)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`179f4659c39bf6aa`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_diff_rand_smooth.py`](src/verify_diff_rand_smooth.py), [`lean/DiffRandSmooth.lean`](lean/DiffRandSmooth.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Gabriel Victorino Cardoso, Sylvain Le Corff (LPSM (UMR\_8001), SU, SCAI), Rafael Pinot (SU, LPSM (UMR\_8001), SCAI) ([arXiv:2612.05402](https://arxiv.org/abs/2612.05402), *Improving Randomized Smoothing Certificates Through Guiding Diffusion-based Denoisers*) study Improving Randomized Smoothing Certificates Through Guiding Diffusion-based Denoisers.

## Our Verified Contribution

1. **Universal Certified-Radius Improvement proving strictly larger guided-diffusion smoothing radius `rBase < rGuid` guarantees positive robustness gain `1 <= rGuid - rBase` with exact decomposition `rBase + (rGuid - rBase) = rGuid` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Guided-Diffusion Randomized Smoothing Radius-Expansion Law) (Python `0/0/0`, `179f4659c39bf6aa`):** exact-Q/integer verification.
