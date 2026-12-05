# A Minimal Masked Diffusion Language Model as an Associative Memory: Constructive Lean 4 Universal Masked-Sequence Partition proving sequence length `nTot` partitioned into unmasked associative-cue tokens `nVis` and masked diffusion targets `1 <= nMsk` (`nVis + nMsk = nTot`) satisfies `nVis < nTot` and `nTot - nVis = nMsk`.

- **Original Paper:** Filippo Elgorni, Carlo Lucibello, [arXiv:2611.36479](https://arxiv.org/abs/2611.36479)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`813c06e7d9754e24`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mask_diff_assoc.py`](src/verify_mask_diff_assoc.py), [`lean/MaskDiffAssoc.lean`](lean/MaskDiffAssoc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Filippo Elgorni, Carlo Lucibello ([arXiv:2611.36479](https://arxiv.org/abs/2611.36479), *A Minimal Masked Diffusion Language Model as an Associative Memory*) study A Minimal Masked Diffusion Language Model as an Associative Memory.

## Our Verified Contribution

1. **Universal Masked-Sequence Partition proving sequence length `nTot` partitioned into unmasked associative-cue tokens `nVis` and masked diffusion targets `1 <= nMsk` (`nVis + nMsk = nTot`) satisfies `nVis < nTot` and `nTot - nVis = nMsk`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Masked Diffusion Language-Model Visible-Cue vs Masked-Target Token Partition) (Python `0/0/0`, `813c06e7d9754e24`):** exact-Q/integer verification.
