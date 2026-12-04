# Robust Pinching Antenna-Assisted ISAC for 3D Extended Target Sensing: Constructive Lean 4 Universal waveguide-pinching proximity law proving positioning a pinching antenna closer to the 3D target (`dPinch < dFixed`) strictly reduces distance-scaled path loss for every positive transmit budget `1 <= P` (`P * dPinch < P * dFixed`)

- **Original Paper:** Ruotong Zhao, Shaokang Hu, Yijia Zhang, Derrick Wing Kwan Ng, [arXiv:2612.00828](https://arxiv.org/abs/2612.00828)
- **Date (UTC):** 2026-12-04T07:17:22Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3e29884b9b8bd8cd`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pinch_ant_isac_3d.py`](src/verify_pinch_ant_isac_3d.py), [`lean/PinchAntIsac3d.lean`](lean/PinchAntIsac3d.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ruotong Zhao, Shaokang Hu, Yijia Zhang, Derrick Wing Kwan Ng ([arXiv:2612.00828](https://arxiv.org/abs/2612.00828), *Robust Pinching Antenna-Assisted ISAC for 3D Extended Target Sensing*) study Robust Pinching Antenna-Assisted ISAC for 3D Extended Target Sensing.

## Our Verified Contribution

1. **Universal waveguide-pinching proximity law proving positioning a pinching antenna closer to the 3D target (`dPinch < dFixed`) strictly reduces distance-scaled path loss for every positive transmit budget `1 <= P` (`P * dPinch < P * dFixed`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Pinching-Antenna 3D-ISAC Shortened-Link Attenuation Dominance) (Python `0/0/0`, `3e29884b9b8bd8cd`):** exact-Q/integer verification.
