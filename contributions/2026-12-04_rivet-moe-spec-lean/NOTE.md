# RIVET: Router-Informed, Verifier-Guided Expert Tailoring for MoE Self-Speculative Decoding: Constructive Lean 4 Universal MoE draft-efficiency bound proving activating fewer tailored experts per token (`kDraft < kFull`) strictly lowers cumulative expert evaluations across `1 <= T` drafted tokens (`T * kDraft < T * kFull`)

- **Original Paper:** Yunhao Wang, Hongyu Zhao, Zhenjia Mo, Zihao Qiu, Yong Zhao, [arXiv:2612.01990](https://arxiv.org/abs/2612.01990)
- **Date (UTC):** 2026-12-04T09:44:35Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`694ee159fedd1354`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rivet_moe_spec.py`](src/verify_rivet_moe_spec.py), [`lean/RivetMoeSpec.lean`](lean/RivetMoeSpec.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yunhao Wang, Hongyu Zhao, Zhenjia Mo, Zihao Qiu, Yong Zhao ([arXiv:2612.01990](https://arxiv.org/abs/2612.01990), *RIVET: Router-Informed, Verifier-Guided Expert Tailoring for MoE Self-Speculative Decoding*) study RIVET: Router-Informed, Verifier-Guided Expert Tailoring for MoE Self-Speculative Decoding.

## Our Verified Contribution

1. **Universal MoE draft-efficiency bound proving activating fewer tailored experts per token (`kDraft < kFull`) strictly lowers cumulative expert evaluations across `1 <= T` drafted tokens (`T * kDraft < T * kFull`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (RIVET MoE Self-Speculative Decoding Active-Expert Compute Dominance) (Python `0/0/0`, `694ee159fedd1354`):** exact-Q/integer verification.
