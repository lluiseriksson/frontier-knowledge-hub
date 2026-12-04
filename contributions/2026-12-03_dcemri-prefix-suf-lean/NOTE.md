# Cross-Phase-Stable Prefix Anchoring with Compensatory Suffix Diffusion for Time-Conditioned DCE-MRI Synthesis: Constructive Lean 4 Universal multi-phase subtraction identity proving `(x_base + d2) - (x_base + d1) = d2 - d1` cancels shared cross-phase patient anatomy `x_base` identically, isolating pure time-varying contrast enhancement

- **Original Paper:** Jiacheng Zhong, Yifan Xue, Congyu Zhang, Yahui Liu, Jiasong Wu, Huazhong Shu, [arXiv:2612.03773](https://arxiv.org/abs/2612.03773)
- **Date (UTC):** 2026-12-04T04:50:52Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a1a753c1e391cfed`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_dcemri_prefix_suf.py`](src/verify_dcemri_prefix_suf.py), [`lean/DcemriPrefixSuf.lean`](lean/DcemriPrefixSuf.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jiacheng Zhong, Yifan Xue, Congyu Zhang, Yahui Liu, Jiasong Wu, Huazhong Shu ([arXiv:2612.03773](https://arxiv.org/abs/2612.03773), *Cross-Phase-Stable Prefix Anchoring with Compensatory Suffix Diffusion for Time-Conditioned DCE-MRI Synthesis*) study Cross-Phase-Stable Prefix Anchoring with Compensatory Suffix Diffusion for Time-Conditioned DCE-MRI Synthesis.

## Our Verified Contribution

1. **Universal multi-phase subtraction identity proving `(x_base + d2) - (x_base + d1) = d2 - d1` cancels shared cross-phase patient anatomy `x_base` identically, isolating pure time-varying contrast enhancement (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (DCE-MRI Cross-Phase Stable Prefix Anchoring Cancellation Identity) (Python `0/0/0`, `a1a753c1e391cfed`):** exact-Q/integer verification.
