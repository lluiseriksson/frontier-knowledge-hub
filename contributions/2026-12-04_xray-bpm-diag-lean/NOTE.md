# Diagnostics in Light Sources I: Front-end X-ray Beam Position Monitors: Constructive Lean 4 Universal Blade-Photocurrent Centering Identity proving opposing blade photocurrents `(pL, pR)` satisfy `min pL pR + Int.natAbs ((pL : Int) - (pR : Int)) = max pL pR`, achieving exact on-axis beam alignment iff balanced (`pL = pR`)

- **Original Paper:** Lorraine Bobb, [arXiv:2612.04675](https://arxiv.org/abs/2612.04675)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`15a15ed5d97cbd2b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_xray_bpm_diag.py`](src/verify_xray_bpm_diag.py), [`lean/XrayBpmDiag.lean`](lean/XrayBpmDiag.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Lorraine Bobb ([arXiv:2612.04675](https://arxiv.org/abs/2612.04675), *Diagnostics in Light Sources I: Front-end X-ray Beam Position Monitors*) study Diagnostics in Light Sources I: Front-end X-ray Beam Position Monitors.

## Our Verified Contribution

1. **Universal Blade-Photocurrent Centering Identity proving opposing blade photocurrents `(pL, pR)` satisfy `min pL pR + Int.natAbs ((pL : Int) - (pR : Int)) = max pL pR`, achieving exact on-axis beam alignment iff balanced (`pL = pR`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Front-End X-Ray Beam-Position-Monitor Centering Symmetry Law) (Python `0/0/0`, `15a15ed5d97cbd2b`):** exact-Q/integer verification.
