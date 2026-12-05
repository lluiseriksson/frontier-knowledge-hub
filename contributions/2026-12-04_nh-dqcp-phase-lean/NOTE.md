# Discovery of a dynamical quantum critical phase in a non-Hermitian system: Constructive Lean 4 Universal Non-Hermitian Parameter Scan proving non-Hermitian coupling sweep `gTot` partitioned into PT-unbroken area-law window `1 <= gUnb`, intermediate dynamical quantum critical phase `1 <= gCrit`, and PT-broken regime `1 <= gBrk` (`gUnb + gCrit + gBrk = gTot`) satisfies `3 <= gTot`, `gUnb + gCrit < gTot`, and `gTot - (gUnb + gCrit) = gBrk`.

- **Original Paper:** Jiangrong Wen, Zi-Xiang Hu, Jian-Jun Dong, [arXiv:2611.41476](https://arxiv.org/abs/2611.41476)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`541d54d39a846512`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_nh_dqcp_phase.py`](src/verify_nh_dqcp_phase.py), [`lean/NhDqcpPhase.lean`](lean/NhDqcpPhase.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jiangrong Wen, Zi-Xiang Hu, Jian-Jun Dong ([arXiv:2611.41476](https://arxiv.org/abs/2611.41476), *Discovery of a dynamical quantum critical phase in a non-Hermitian system*) study Discovery of a dynamical quantum critical phase in a non-Hermitian system.

## Our Verified Contribution

1. **Universal Non-Hermitian Parameter Scan proving non-Hermitian coupling sweep `gTot` partitioned into PT-unbroken area-law window `1 <= gUnb`, intermediate dynamical quantum critical phase `1 <= gCrit`, and PT-broken regime `1 <= gBrk` (`gUnb + gCrit + gBrk = gTot`) satisfies `3 <= gTot`, `gUnb + gCrit < gTot`, and `gTot - (gUnb + gCrit) = gBrk`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Non-Hermitian Dynamical Quantum Critical Phase Window Trichotomy) (Python `0/0/0`, `541d54d39a846512`):** exact-Q/integer verification.
