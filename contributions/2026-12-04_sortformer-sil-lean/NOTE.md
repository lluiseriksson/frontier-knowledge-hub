# When the Output Goes Silent: Diagnosing Temporal Readout Mismatch in Streaming Sortformer: Constructive Lean 4 Universal Readout-Lag Conservation proving positive streaming readout mismatch `1 <= lag` strictly delays diarization output `tEmit < tEmit + lag` while reducing lag by `k <= lag` recovers exact timestamp advance

- **Original Paper:** Wenxuan He, Zewei Li, Yongke Yang, Yunpeng Li, Yuze Li, Yin Cao, Shan Liang, [arXiv:2612.05889](https://arxiv.org/abs/2612.05889)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ac2c15b2e3985101`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sortformer_sil.py`](src/verify_sortformer_sil.py), [`lean/SortformerSil.lean`](lean/SortformerSil.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Wenxuan He, Zewei Li, Yongke Yang, Yunpeng Li, Yuze Li, Yin Cao, Shan Liang ([arXiv:2612.05889](https://arxiv.org/abs/2612.05889), *When the Output Goes Silent: Diagnosing Temporal Readout Mismatch in Streaming Sortformer*) study When the Output Goes Silent: Diagnosing Temporal Readout Mismatch in Streaming Sortformer.

## Our Verified Contribution

1. **Universal Readout-Lag Conservation proving positive streaming readout mismatch `1 <= lag` strictly delays diarization output `tEmit < tEmit + lag` while reducing lag by `k <= lag` recovers exact timestamp advance (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Streaming Sortformer Temporal Readout-Mismatch Delay Bound) (Python `0/0/0`, `ac2c15b2e3985101`):** exact-Q/integer verification.
