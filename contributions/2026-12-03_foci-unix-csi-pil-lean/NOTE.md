# FoCI-UniX: A Unified Foundation Model for Cross-Band CSI Reconstruction: Constructive Lean 4 Universal multi-band pilot-overhead savings proving reconstructing target-band CSI from `ps <= pd` sparse pilots across `B` bands saves exact `B * (pd - ps)` pilot resource elements

- **Original Paper:** Zihang Zeng, Hongpu Zhang, Shu Sun, Ruifeng Gao, Tongjia Zhang, Feng Yang, [arXiv:2612.01592](https://arxiv.org/abs/2612.01592)
- **Date (UTC):** 2026-12-04T04:50:38Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`73bfd3314244368f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_foci_unix_csi_pil.py`](src/verify_foci_unix_csi_pil.py), [`lean/FociUnixCsiPil.lean`](lean/FociUnixCsiPil.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zihang Zeng, Hongpu Zhang, Shu Sun, Ruifeng Gao, Tongjia Zhang, Feng Yang ([arXiv:2612.01592](https://arxiv.org/abs/2612.01592), *FoCI-UniX: A Unified Foundation Model for Cross-Band CSI Reconstruction*) study FoCI-UniX: A Unified Foundation Model for Cross-Band CSI Reconstruction.

## Our Verified Contribution

1. **Universal multi-band pilot-overhead savings proving reconstructing target-band CSI from `ps <= pd` sparse pilots across `B` bands saves exact `B * (pd - ps)` pilot resource elements (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (FoCI-UniX Cross-Band Sparse-Pilot Overhead Reduction Identity) (Python `0/0/0`, `73bfd3314244368f`):** exact-Q/integer verification.
