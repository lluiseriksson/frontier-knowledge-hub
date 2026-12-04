# Sweep #4392 — VLMat: VLM-Guided Multi-View Material Estimation for Complex Scenes: Constructive Lean 4 Universal PBR energy conservation proving whenever diffuse reflectance `d` plus specular reflectance `s` stay within unit incident energy `E` (`d + s <= E`), absorbed energy `E - (d + s)` conserves `(d + s) + (E - (d + s)) = E` (`arXiv:2612.00713`)

- **Date (UTC):** 2026-12-04T12:05:49Z
- **Original author(s):** Hongyi Gao, Cong Wang, Gang Xu, Qi Wang, Zheng Dong, James Tompkin ([arXiv:2612.00713](https://arxiv.org/abs/2612.00713))
- **Contribution:** `contributions/2026-12-04_vlmat-mv-albedo-lean` (#4289)
- **Verification:** Python `0/0/0` (`4a3e32077bf8b522`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal PBR energy conservation proving whenever diffuse reflectance `d` plus specular reflectance `s` stay within unit incident energy `E` (`d + s <= E`), absorbed energy `E - (d + s)` conserves `(d + s) + (E - (d + s)) = E` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (VLMat Physically-Based Albedo-Specular Energy Conservation) (`0/0/0`):** exact arithmetic audit (`4a3e32077bf8b522`).
