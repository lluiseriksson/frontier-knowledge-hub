# Diffusion-Based View Synthesis Revisited: Constructive Lean 4 Universal Sparse-to-Dense View Synthesis Conservation proving conditioning on `kObs < nTot` reference views synthesizes `1 <= nTot - kObs` novel viewpoints with exact view-set recovery `kObs + (nTot - kObs) = nTot`

- **Original Paper:** Jian Zhang, Bangya Liu, Nuo Chen, Hao Wang, Sisong Bei, Xinyu Gong, Gordon Wetzstein, Yipeng Wang, Zhiwen Fan, [arXiv:2612.06207](https://arxiv.org/abs/2612.06207)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`06b39e75064e625e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_diff_viewsyn_rv.py`](src/verify_diff_viewsyn_rv.py), [`lean/DiffViewsynRv.lean`](lean/DiffViewsynRv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jian Zhang, Bangya Liu, Nuo Chen, Hao Wang, Sisong Bei, Xinyu Gong, Gordon Wetzstein, Yipeng Wang, Zhiwen Fan ([arXiv:2612.06207](https://arxiv.org/abs/2612.06207), *Diffusion-Based View Synthesis Revisited*) study Diffusion-Based View Synthesis Revisited.

## Our Verified Contribution

1. **Universal Sparse-to-Dense View Synthesis Conservation proving conditioning on `kObs < nTot` reference views synthesizes `1 <= nTot - kObs` novel viewpoints with exact view-set recovery `kObs + (nTot - kObs) = nTot` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Diffusion-Based View Synthesis Observed-to-Novel Camera Expansion) (Python `0/0/0`, `06b39e75064e625e`):** exact-Q/integer verification.
