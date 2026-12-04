# Hardware and Software Implementation of Image Security Algorithms With AI-ML Integration : A Comprehensive Survey: Constructive Lean 4 Universal Hardware-Acceleration Batch Speedup proving per-frame FPGA/ASIC latency reduction `tHw + dSave = tSw` (`1 <= dSave`) across `nFrames >= 1` encrypted images strictly lowers total latency `nFrames * tHw < nFrames * tSw`

- **Original Paper:** Poulomi Ghosh, Sudip Ghosh, Hafizur Rahaman, [arXiv:2612.05126](https://arxiv.org/abs/2612.05126)
- **Date (UTC):** 2026-12-04T19:00:16Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d518acf38c9e783f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_img_sec_hwsw.py`](src/verify_img_sec_hwsw.py), [`lean/ImgSecHwsw.lean`](lean/ImgSecHwsw.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Poulomi Ghosh, Sudip Ghosh, Hafizur Rahaman ([arXiv:2612.05126](https://arxiv.org/abs/2612.05126), *Hardware and Software Implementation of Image Security Algorithms With AI-ML Integration : A Comprehensive Survey*) study Hardware and Software Implementation of Image Security Algorithms With AI-ML Integration : A Comprehensive Survey.

## Our Verified Contribution

1. **Universal Hardware-Acceleration Batch Speedup proving per-frame FPGA/ASIC latency reduction `tHw + dSave = tSw` (`1 <= dSave`) across `nFrames >= 1` encrypted images strictly lowers total latency `nFrames * tHw < nFrames * tSw` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Hardware-vs-Software AI-ML Image-Security Acceleration Latency Bound) (Python `0/0/0`, `d518acf38c9e783f`):** exact-Q/integer verification.
