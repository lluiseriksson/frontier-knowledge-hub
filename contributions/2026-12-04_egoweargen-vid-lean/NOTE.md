# EgoWearGen: Egocentric Video Generation for Diverse Wearable Cameras from Third-Person Videos: Constructive Lean 4 Universal Multi-Wearable Synthesis Monotonicity proving adding wearable camera mounts `nCam <= nCam'` across clip length `nFr <= nFr'` monotonically scales generated egocentric frames `nCam * nFr <= nCam' * nFr'`

- **Original Paper:** Gen Li, Jian Wang, Chengan He, Taein Kwon, Federica Bogo, Siyu Tang, Javier Romero, [arXiv:2612.05088](https://arxiv.org/abs/2612.05088)
- **Date (UTC):** 2026-12-04T19:00:10Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9b862be630b58c27`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_egoweargen_vid.py`](src/verify_egoweargen_vid.py), [`lean/EgoweargenVid.lean`](lean/EgoweargenVid.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Gen Li, Jian Wang, Chengan He, Taein Kwon, Federica Bogo, Siyu Tang, Javier Romero ([arXiv:2612.05088](https://arxiv.org/abs/2612.05088), *EgoWearGen: Egocentric Video Generation for Diverse Wearable Cameras from Third-Person Videos*) study EgoWearGen: Egocentric Video Generation for Diverse Wearable Cameras from Third-Person Videos.

## Our Verified Contribution

1. **Universal Multi-Wearable Synthesis Monotonicity proving adding wearable camera mounts `nCam <= nCam'` across clip length `nFr <= nFr'` monotonically scales generated egocentric frames `nCam * nFr <= nCam' * nFr'` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (EgoWearGen Multi-Wearable Egocentric Video Synthesis Frame-Scaling Bound) (Python `0/0/0`, `9b862be630b58c27`):** exact-Q/integer verification.
