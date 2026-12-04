# The Binary Speaks: Fine-Tuning a Vision-Language Model to Identify and Describe Malware from its Bytes: Constructive Lean 4 Universal Lossless Byte-Grid Packing proving choosing image height `h = (nBytes + w - 1) / w` for row width `w >= 1` guarantees `nBytes <= h * w` with padding strictly less than one scanline `h * w - nBytes < w`

- **Original Paper:** Saraga Sakthidharan, Naveen P J, Nandakrishna Giri, Vinod P, Antonino Nocera, [arXiv:2612.05620](https://arxiv.org/abs/2612.05620)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`cc6536128982e2e4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_binary_vlm_malw.py`](src/verify_binary_vlm_malw.py), [`lean/BinaryVlmMalw.lean`](lean/BinaryVlmMalw.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Saraga Sakthidharan, Naveen P J, Nandakrishna Giri, Vinod P, Antonino Nocera ([arXiv:2612.05620](https://arxiv.org/abs/2612.05620), *The Binary Speaks: Fine-Tuning a Vision-Language Model to Identify and Describe Malware from its Bytes*) study The Binary Speaks: Fine-Tuning a Vision-Language Model to Identify and Describe Malware from its Bytes.

## Our Verified Contribution

1. **Universal Lossless Byte-Grid Packing proving choosing image height `h = (nBytes + w - 1) / w` for row width `w >= 1` guarantees `nBytes <= h * w` with padding strictly less than one scanline `h * w - nBytes < w` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Malware Binary-to-Image Lossless Byte-Grid Packing Conservation) (Python `0/0/0`, `cc6536128982e2e4`):** exact-Q/integer verification.
