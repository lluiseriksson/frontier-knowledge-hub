# Sweep #5439 — The Binary Speaks: Fine-Tuning a Vision-Language Model to Identify and Describe Malware from its Bytes: Constructive Lean 4 Universal Lossless Byte-Grid Packing proving choosing image height `h = (nBytes + w - 1) / w` for row width `w >= 1` guarantees `nBytes <= h * w` with padding strictly less than one scanline `h * w - nBytes < w` (`arXiv:2612.05620`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Saraga Sakthidharan, Naveen P J, Nandakrishna Giri, Vinod P, Antonino Nocera ([arXiv:2612.05620](https://arxiv.org/abs/2612.05620))
- **Contribution:** `contributions/2026-12-04_binary-vlm-malw-lean` (#5275)
- **Verification:** Python `0/0/0` (`cc6536128982e2e4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Lossless Byte-Grid Packing proving choosing image height `h = (nBytes + w - 1) / w` for row width `w >= 1` guarantees `nBytes <= h * w` with padding strictly less than one scanline `h * w - nBytes < w` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Malware Binary-to-Image Lossless Byte-Grid Packing Conservation) (`0/0/0`):** exact arithmetic audit (`cc6536128982e2e4`).
