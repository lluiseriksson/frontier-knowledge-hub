# Picture over Parallax: A Cue-Conflict Study of Feed-Forward 3D Reconstruction Models: Constructive Lean 4 Universal cue-conflict decomposition proving predicted depth `z_hat` cannot simultaneously agree with both contradictory cues (`z_pic < z_par`), because `(z_hat - z_pic) + (z_par - z_hat) = z_par - z_pic > 0`

- **Original Paper:** Zichuan Zhan, Xinyi Li, Rei Li, [arXiv:2612.03965](https://arxiv.org/abs/2612.03965)
- **Date (UTC):** 2026-12-04T04:50:45Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`27f9dc64d92b5a09`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pic_over_parallax.py`](src/verify_pic_over_parallax.py), [`lean/PicOverParallax.lean`](lean/PicOverParallax.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zichuan Zhan, Xinyi Li, Rei Li ([arXiv:2612.03965](https://arxiv.org/abs/2612.03965), *Picture over Parallax: A Cue-Conflict Study of Feed-Forward 3D Reconstruction Models*) study Picture over Parallax: A Cue-Conflict Study of Feed-Forward 3D Reconstruction Models.

## Our Verified Contribution

1. **Universal cue-conflict decomposition proving predicted depth `z_hat` cannot simultaneously agree with both contradictory cues (`z_pic < z_par`), because `(z_hat - z_pic) + (z_par - z_hat) = z_par - z_pic > 0` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Feed-Forward 3D Reconstruction Picture-vs-Parallax Cue-Conflict Separation) (Python `0/0/0`, `27f9dc64d92b5a09`):** exact-Q/integer verification.
