# Safety-Conditioned Motion Tracking for Humanoid Robots: Constructive Lean 4 Universal obstacle-clearance safety margin proving `d_safe + margin <= d_obs` with strictly positive margin `1 <= margin` guarantees collision-free separation `d_safe < d_obs` even under bounded tracking disturbance `e <= margin`

- **Original Paper:** Daniel Morton, Marco Pavone, Carmelo Sferrazza, Koushil Sreenath, [arXiv:2612.03087](https://arxiv.org/abs/2612.03087)
- **Date (UTC):** 2026-12-04T02:34:52Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`eade188887e8b6ff`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_safe_cond_hum_track.py`](src/verify_safe_cond_hum_track.py), [`lean/SafeCondHumTrack.lean`](lean/SafeCondHumTrack.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Daniel Morton, Marco Pavone, Carmelo Sferrazza, Koushil Sreenath ([arXiv:2612.03087](https://arxiv.org/abs/2612.03087), *Safety-Conditioned Motion Tracking for Humanoid Robots*) study Safety-Conditioned Motion Tracking for Humanoid Robots.

## Our Verified Contribution

1. **Universal obstacle-clearance safety margin proving `d_safe + margin <= d_obs` with strictly positive margin `1 <= margin` guarantees collision-free separation `d_safe < d_obs` even under bounded tracking disturbance `e <= margin` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Safety-Conditioned Humanoid Motion Tracking Strict Clearance Margin) (Python `0/0/0`, `eade188887e8b6ff`):** exact-Q/integer verification.
