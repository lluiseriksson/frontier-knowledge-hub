# Learning Memory Update Policies for Streaming Video Understanding through Reinforcement Learning: Constructive Lean 4 Universal Memory-Slot Capacity Invariant proving that starting within capacity `m0 <= mCap`, inserting `nIns` new frame tokens while evicting at least `nEv >= nIns` old tokens (`m0 + nIns = m1 + nEv`) guarantees `m1 <= m0 ∧ m1 <= mCap`

- **Original Paper:** Xiaokun Sun, Shida Wang, Zhou Tao, Xiang Chen, Yalong Guan, Haoke Xiao, Xiangyu Wu, Linli Xu, [arXiv:2612.04928](https://arxiv.org/abs/2612.04928)
- **Date (UTC):** 2026-12-04T18:59:43Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`27f7660bfb38dbcd`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mem_upd_vid_rl.py`](src/verify_mem_upd_vid_rl.py), [`lean/MemUpdVidRl.lean`](lean/MemUpdVidRl.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xiaokun Sun, Shida Wang, Zhou Tao, Xiang Chen, Yalong Guan, Haoke Xiao, Xiangyu Wu, Linli Xu ([arXiv:2612.04928](https://arxiv.org/abs/2612.04928), *Learning Memory Update Policies for Streaming Video Understanding through Reinforcement Learning*) study Learning Memory Update Policies for Streaming Video Understanding through Reinforcement Learning.

## Our Verified Contribution

1. **Universal Memory-Slot Capacity Invariant proving that starting within capacity `m0 <= mCap`, inserting `nIns` new frame tokens while evicting at least `nEv >= nIns` old tokens (`m0 + nIns = m1 + nEv`) guarantees `m1 <= m0 ∧ m1 <= mCap` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (RL Streaming-Video Memory-Update Slot-Capacity Invariant) (Python `0/0/0`, `27f7660bfb38dbcd`):** exact-Q/integer verification.
