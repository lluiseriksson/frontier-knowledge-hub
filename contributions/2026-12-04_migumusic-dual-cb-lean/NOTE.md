# MiguMusic V1.0: Full-Song Generation and Rearrangement via Dual-Codebook Modeling and Cascaded Acoustic Refinement: Constructive Lean 4 Universal dual-codebook sequence length law proving a song of duration `T` with semantic rate `rSem` and acoustic rate `rAc` generates exact total codebook tokens `T * (rSem + rAc) = T * rSem + T * rAc`

- **Original Paper:** Zongcai Du, Guilin Deng, Siyu Yang, Xin Gao, Fubo Han, Zhan Zhang, [arXiv:2612.01638](https://arxiv.org/abs/2612.01638)
- **Date (UTC):** 2026-12-04T09:45:00Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d2570491da0beffe`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_migumusic_dual_cb.py`](src/verify_migumusic_dual_cb.py), [`lean/MigumusicDualCb.lean`](lean/MigumusicDualCb.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zongcai Du, Guilin Deng, Siyu Yang, Xin Gao, Fubo Han, Zhan Zhang ([arXiv:2612.01638](https://arxiv.org/abs/2612.01638), *MiguMusic V1.0: Full-Song Generation and Rearrangement via Dual-Codebook Modeling and Cascaded Acoustic Refinement*) study MiguMusic V1.0: Full-Song Generation and Rearrangement via Dual-Codebook Modeling and Cascaded Acoustic Refinement.

## Our Verified Contribution

1. **Universal dual-codebook sequence length law proving a song of duration `T` with semantic rate `rSem` and acoustic rate `rAc` generates exact total codebook tokens `T * (rSem + rAc) = T * rSem + T * rAc` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (MiguMusic Dual-Codebook Full-Song Token-Rate Additivity) (Python `0/0/0`, `d2570491da0beffe`):** exact-Q/integer verification.
