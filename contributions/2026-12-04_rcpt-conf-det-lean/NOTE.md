# RCPT: Towards Reliable Confidence Post-Training in Object Detection: Constructive Lean 4 Universal Weighted-Bin ECE Contraction proving that when confidence post-training shrinks per-bin calibration gaps `g1' <= g1` and `g2' <= g2` under fixed bin counts `w1, w2`, total weighted ECE contracts `w1 * g1' + w2 * g2' <= w1 * g1 + w2 * g2`

- **Original Paper:** Xiaohan Zhang, Wangping Xu, Xiaokai Bai, Yiming Li, Si-Yuan Cao, Xiaoxi Hu, Huang Xu, Hui-Liang Shen, [arXiv:2612.05020](https://arxiv.org/abs/2612.05020)
- **Date (UTC):** 2026-12-04T18:59:59Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f5340a820c990f39`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rcpt_conf_det.py`](src/verify_rcpt_conf_det.py), [`lean/RcptConfDet.lean`](lean/RcptConfDet.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xiaohan Zhang, Wangping Xu, Xiaokai Bai, Yiming Li, Si-Yuan Cao, Xiaoxi Hu, Huang Xu, Hui-Liang Shen ([arXiv:2612.05020](https://arxiv.org/abs/2612.05020), *RCPT: Towards Reliable Confidence Post-Training in Object Detection*) study RCPT: Towards Reliable Confidence Post-Training in Object Detection.

## Our Verified Contribution

1. **Universal Weighted-Bin ECE Contraction proving that when confidence post-training shrinks per-bin calibration gaps `g1' <= g1` and `g2' <= g2` under fixed bin counts `w1, w2`, total weighted ECE contracts `w1 * g1' + w2 * g2' <= w1 * g1 + w2 * g2` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (RCPT Object-Detection Post-Training Calibration-Error Contraction Bound) (Python `0/0/0`, `f5340a820c990f39`):** exact-Q/integer verification.
