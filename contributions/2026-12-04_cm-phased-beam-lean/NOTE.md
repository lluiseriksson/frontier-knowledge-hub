# Constant-Modulus Phased-Array Transmit Beamformer Design for Beampattern Matching: Constructive Lean 4 Universal Constant-Modulus Array-Power Identity proving `1 <= N` uniform-amplitude antenna elements each radiating `pEl` satisfy `pEl <= N * pEl` with exact complementary array power `N * pEl - pEl = (N - 1) * pEl`

- **Original Paper:** Berkan Kilic, Kenan Turbic, Slawomir Stanczak, [arXiv:2612.06126](https://arxiv.org/abs/2612.06126)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d8fac8ff8f41cfd4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cm_phased_beam.py`](src/verify_cm_phased_beam.py), [`lean/CmPhasedBeam.lean`](lean/CmPhasedBeam.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Berkan Kilic, Kenan Turbic, Slawomir Stanczak ([arXiv:2612.06126](https://arxiv.org/abs/2612.06126), *Constant-Modulus Phased-Array Transmit Beamformer Design for Beampattern Matching*) study Constant-Modulus Phased-Array Transmit Beamformer Design for Beampattern Matching.

## Our Verified Contribution

1. **Universal Constant-Modulus Array-Power Identity proving `1 <= N` uniform-amplitude antenna elements each radiating `pEl` satisfy `pEl <= N * pEl` with exact complementary array power `N * pEl - pEl = (N - 1) * pEl` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Constant-Modulus Phased-Array Uniform-Power Conservation) (Python `0/0/0`, `d8fac8ff8f41cfd4`):** exact-Q/integer verification.
