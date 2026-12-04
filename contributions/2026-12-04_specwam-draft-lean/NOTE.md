# SpecWAM: Unlocking Real-Time World Action Models in One GPU-Hour with Draft-and-Correct Decoding: Constructive Lean 4 Universal Draft-and-Correct Speedup Bound proving that for lookahead `k >= 2` with per-step draft cost `cD` and target verification cost `cV` satisfying `k * cD < (k - 1) * cV`, total speculative latency strictly beats autoregressive decoding `k * cD + cV < k * cV`

- **Original Paper:** Yuye Li, Liulei Li, Ruoyu Qi, Guanghui Ren, Wei-Shi Zheng, Wenguan Wang, [arXiv:2612.05210](https://arxiv.org/abs/2612.05210)
- **Date (UTC):** 2026-12-04T19:00:34Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5f08e117952f455b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_specwam_draft.py`](src/verify_specwam_draft.py), [`lean/SpecwamDraft.lean`](lean/SpecwamDraft.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yuye Li, Liulei Li, Ruoyu Qi, Guanghui Ren, Wei-Shi Zheng, Wenguan Wang ([arXiv:2612.05210](https://arxiv.org/abs/2612.05210), *SpecWAM: Unlocking Real-Time World Action Models in One GPU-Hour with Draft-and-Correct Decoding*) study SpecWAM: Unlocking Real-Time World Action Models in One GPU-Hour with Draft-and-Correct Decoding.

## Our Verified Contribution

1. **Universal Draft-and-Correct Speedup Bound proving that for lookahead `k >= 2` with per-step draft cost `cD` and target verification cost `cV` satisfying `k * cD < (k - 1) * cV`, total speculative latency strictly beats autoregressive decoding `k * cD + cV < k * cV` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (SpecWAM Draft-and-Correct Real-Time World-Action Decoding Speedup Bound) (Python `0/0/0`, `5f08e117952f455b`):** exact-Q/integer verification.
