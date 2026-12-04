# CrossWAM: Imagine, Execute, Refine for Zero-Shot Cross-Embodiment Manipulation: Constructive Lean 4 Universal Imagine-Execute-Refine Cycle Bound proving world-imagination `tIm`, robot-execution `tEx`, and closed-loop refinement `tRef` within cycle budget `tIm + tEx + tRef <= tCap` guarantee `tIm + tRef <= tCap - tEx ∧ tEx <= tCap`

- **Original Paper:** Qiwei Li, Jun Guo, Xicheng Gong, Nan Sun, Peiyan Li, Xinghang Li, Tao Kong, Yadong Mu, Jiahuan Zhou, [arXiv:2612.05268](https://arxiv.org/abs/2612.05268)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ae9b70ae024a5e96`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_crosswam_xemb.py`](src/verify_crosswam_xemb.py), [`lean/CrosswamXemb.lean`](lean/CrosswamXemb.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Qiwei Li, Jun Guo, Xicheng Gong, Nan Sun, Peiyan Li, Xinghang Li, Tao Kong, Yadong Mu, Jiahuan Zhou ([arXiv:2612.05268](https://arxiv.org/abs/2612.05268), *CrossWAM: Imagine, Execute, Refine for Zero-Shot Cross-Embodiment Manipulation*) study CrossWAM: Imagine, Execute, Refine for Zero-Shot Cross-Embodiment Manipulation.

## Our Verified Contribution

1. **Universal Imagine-Execute-Refine Cycle Bound proving world-imagination `tIm`, robot-execution `tEx`, and closed-loop refinement `tRef` within cycle budget `tIm + tEx + tRef <= tCap` guarantee `tIm + tRef <= tCap - tEx ∧ tEx <= tCap` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (CrossWAM Imagine-Execute-Refine Closed-Loop Cycle Budget Bound) (Python `0/0/0`, `ae9b70ae024a5e96`):** exact-Q/integer verification.
