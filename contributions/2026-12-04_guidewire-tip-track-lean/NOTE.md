# A Vision Model for Localisation and Motion Prediction in Autonomous Guidewire Navigation: Constructive Lean 4 Universal endovascular clearance safety proving keeping predicted guidewire tip offset strictly inside vessel lumen radius (`dTip < rVes`) guarantees strictly positive wall clearance (`1 <= rVes - dTip` and `dTip + (rVes - dTip) = rVes`)

- **Original Paper:** Phurin Rintanalert, Weiyuan Deng, Harry Robertshaw, Thomas Booth, Alejandro Granados, [arXiv:2612.01074](https://arxiv.org/abs/2612.01074)
- **Date (UTC):** 2026-12-04T12:05:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c48f985b7a1ce3cd`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_guidewire_tip_track.py`](src/verify_guidewire_tip_track.py), [`lean/GuidewireTipTrack.lean`](lean/GuidewireTipTrack.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Phurin Rintanalert, Weiyuan Deng, Harry Robertshaw, Thomas Booth, Alejandro Granados ([arXiv:2612.01074](https://arxiv.org/abs/2612.01074), *A Vision Model for Localisation and Motion Prediction in Autonomous Guidewire Navigation*) study A Vision Model for Localisation and Motion Prediction in Autonomous Guidewire Navigation.

## Our Verified Contribution

1. **Universal endovascular clearance safety proving keeping predicted guidewire tip offset strictly inside vessel lumen radius (`dTip < rVes`) guarantees strictly positive wall clearance (`1 <= rVes - dTip` and `dTip + (rVes - dTip) = rVes`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Autonomous Guidewire Navigation Vessel-Wall Clearance Invariant) (Python `0/0/0`, `c48f985b7a1ce3cd`):** exact-Q/integer verification.
