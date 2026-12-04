# Sweep #5639 — Scalable Transformer Tap Estimation for Realistic MV/LV Distribution Networks: Constructive Lean 4 Universal OLTC Tap-Step Linearity & Strict Monotonicity proving for positive voltage step `1 <= dv` and tap indices `k1 < k2` in `Int`, regulated voltage satisfies `(vNom + k2 * dv) - (vNom + k1 * dv) = (k2 - k1) * dv` and `vNom + k1 * dv < vNom + k2 * dv` (`arXiv:2612.06052`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Senne Stieners, Mohamed Numair, Marta Vanin ([arXiv:2612.06052](https://arxiv.org/abs/2612.06052))
- **Contribution:** `contributions/2026-12-04_mv-lv-tap-est-lean` (#5475)
- **Verification:** Python `0/0/0` (`9e0e81b709e6564a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal OLTC Tap-Step Linearity & Strict Monotonicity proving for positive voltage step `1 <= dv` and tap indices `k1 < k2` in `Int`, regulated voltage satisfies `(vNom + k2 * dv) - (vNom + k1 * dv) = (k2 - k1) * dv` and `vNom + k1 * dv < vNom + k2 * dv` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (MV/LV Distribution Transformer Discrete Tap-Voltage Monotonicity) (`0/0/0`):** exact arithmetic audit (`9e0e81b709e6564a`).
