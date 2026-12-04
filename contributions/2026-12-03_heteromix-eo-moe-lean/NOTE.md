# HeteroMix: A Metadata-Conditioned Mixture-of-Experts Foundation Model for Heterogeneous Earth Observation: Constructive Lean 4 Universal heterogeneous-MoE capacity bound proving combining shared cross-modal experts `es` with modality-specific optical (`1 <= eo`) and SAR (`1 <= er`) experts strictly expands expert capacity (`es + 2 <= es + eo + er`)

- **Original Paper:** Jin Sun, Xue Wang, Chao Niu, Renjie Ji, Xikang Yue, Jingyi Feng, [arXiv:2612.03257](https://arxiv.org/abs/2612.03257)
- **Date (UTC):** 2026-12-04T04:51:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e481cbc9638cf239`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_heteromix_eo_moe.py`](src/verify_heteromix_eo_moe.py), [`lean/HeteromixEoMoe.lean`](lean/HeteromixEoMoe.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jin Sun, Xue Wang, Chao Niu, Renjie Ji, Xikang Yue, Jingyi Feng ([arXiv:2612.03257](https://arxiv.org/abs/2612.03257), *HeteroMix: A Metadata-Conditioned Mixture-of-Experts Foundation Model for Heterogeneous Earth Observation*) study HeteroMix: A Metadata-Conditioned Mixture-of-Experts Foundation Model for Heterogeneous Earth Observation.

## Our Verified Contribution

1. **Universal heterogeneous-MoE capacity bound proving combining shared cross-modal experts `es` with modality-specific optical (`1 <= eo`) and SAR (`1 <= er`) experts strictly expands expert capacity (`es + 2 <= es + eo + er`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (HeteroMix Earth-Observation MoE Shared-plus-Modality-Specific Expert Dominance) (Python `0/0/0`, `e481cbc9638cf239`):** exact-Q/integer verification.
