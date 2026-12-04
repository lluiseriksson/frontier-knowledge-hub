# M-TaSA: Two-Phased Deep Predictive Learning of Multi-Fingertip Tactile Sensory Attenuation for In-Hand Grasp and Manipulation: Constructive Lean 4 Universal efference-copy attenuation proving subtracting self-generated tactile prediction `sPred` from measured fingertip force `sRaw = sPred + sExt` recovers exact external contact force `(sPred + sExt) - sPred = sExt`

- **Original Paper:** Pranav Ponnivalavan, Satoshi Funabashi, Alexander Schmitz, Tetsuya Ogata, Shigeki Sugano, [arXiv:2612.00827](https://arxiv.org/abs/2612.00827)
- **Date (UTC):** 2026-12-04T12:05:39Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8d208fbab1340a01`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mtasa_finger_atten.py`](src/verify_mtasa_finger_atten.py), [`lean/MtasaFingerAtten.lean`](lean/MtasaFingerAtten.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Pranav Ponnivalavan, Satoshi Funabashi, Alexander Schmitz, Tetsuya Ogata, Shigeki Sugano ([arXiv:2612.00827](https://arxiv.org/abs/2612.00827), *M-TaSA: Two-Phased Deep Predictive Learning of Multi-Fingertip Tactile Sensory Attenuation for In-Hand Grasp and Manipulation*) study M-TaSA: Two-Phased Deep Predictive Learning of Multi-Fingertip Tactile Sensory Attenuation for In-Hand Grasp and Manipulation.

## Our Verified Contribution

1. **Universal efference-copy attenuation proving subtracting self-generated tactile prediction `sPred` from measured fingertip force `sRaw = sPred + sExt` recovers exact external contact force `(sPred + sExt) - sPred = sExt` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (M-TaSA Multi-Fingertip Tactile Sensory-Attenuation Signal Separation) (Python `0/0/0`, `8d208fbab1340a01`):** exact-Q/integer verification.
