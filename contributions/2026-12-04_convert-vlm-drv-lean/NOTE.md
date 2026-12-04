# ConVeRT: Verifying Offline VLM Constraints for Weather-Aware Driving Policy Fine-Tuning: Constructive Lean 4 Universal Offline-Constraint Safety Improvement proving positive eliminated violations `red >= 1` with `vVer + red = vRaw` forces `vVer < vRaw`

- **Original Paper:** Hao Cheng, Zhouqiao Zhao, Zijin Wang, Xishun Liao, [arXiv:2612.04460](https://arxiv.org/abs/2612.04460)
- **Date (UTC):** 2026-12-04T18:58:24Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`aab727b50778c256`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_convert_vlm_drv.py`](src/verify_convert_vlm_drv.py), [`lean/ConvertVlmDrv.lean`](lean/ConvertVlmDrv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hao Cheng, Zhouqiao Zhao, Zijin Wang, Xishun Liao ([arXiv:2612.04460](https://arxiv.org/abs/2612.04460), *ConVeRT: Verifying Offline VLM Constraints for Weather-Aware Driving Policy Fine-Tuning*) study ConVeRT: Verifying Offline VLM Constraints for Weather-Aware Driving Policy Fine-Tuning.

## Our Verified Contribution

1. **Universal Offline-Constraint Safety Improvement proving positive eliminated violations `red >= 1` with `vVer + red = vRaw` forces `vVer < vRaw` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (ConVeRT Weather-Aware Driving VLM Constraint-Violation Reduction) (Python `0/0/0`, `aab727b50778c256`):** exact-Q/integer verification.
