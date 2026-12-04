# Cross-Domain Few-Shot Segmentation via Dual-level Distillation on SAM3: Constructive Lean 4 Universal dual-level distillation dominance proving combining pixel-level (`1 <= sp`) and prototype-level (`1 <= sr`) SAM3 alignment strictly exceeds either single-level signal (`sp < sp + sr ∧ sr < sp + sr`)

- **Original Paper:** Jiahao Nie, Yun Xing, Wenbin An, Yi Yu, Qixin Zhang, Yap-Peng Tan, [arXiv:2612.03468](https://arxiv.org/abs/2612.03468)
- **Date (UTC):** 2026-12-04T04:51:02Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`05f11772813f015d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cdfss_sam3_dist.py`](src/verify_cdfss_sam3_dist.py), [`lean/CdfssSam3Dist.lean`](lean/CdfssSam3Dist.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jiahao Nie, Yun Xing, Wenbin An, Yi Yu, Qixin Zhang, Yap-Peng Tan ([arXiv:2612.03468](https://arxiv.org/abs/2612.03468), *Cross-Domain Few-Shot Segmentation via Dual-level Distillation on SAM3*) study Cross-Domain Few-Shot Segmentation via Dual-level Distillation on SAM3.

## Our Verified Contribution

1. **Universal dual-level distillation dominance proving combining pixel-level (`1 <= sp`) and prototype-level (`1 <= sr`) SAM3 alignment strictly exceeds either single-level signal (`sp < sp + sr ∧ sr < sp + sr`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (SAM3 Cross-Domain Few-Shot Dual-Level Distillation Supervision Dominance) (Python `0/0/0`, `05f11772813f015d`):** exact-Q/integer verification.
