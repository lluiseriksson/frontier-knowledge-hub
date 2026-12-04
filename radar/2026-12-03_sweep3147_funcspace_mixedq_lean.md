# Sweep #3147 — Where Compression Hurts: Function-Space Sensitivity for Mixed-Precision Neural Network Quantization: Constructive Lean 4 Universal mixed-precision savings proving assigning low bitwidth `bl <= bh` to `ll` insensitive layers while keeping `lh` sensitive layers at `bh` saves exact `ll * (bh - bl)` weight bits per parameter block (`arXiv:2612.03270`)

- **Date (UTC):** 2026-12-04T04:51:10Z
- **Original author(s):** Ravi Dhiman ([arXiv:2612.03270](https://arxiv.org/abs/2612.03270))
- **Contribution:** `contributions/2026-12-03_funcspace-mixedq-lean` (#3056)
- **Verification:** Python `0/0/0` (`5adc46037d375f77`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal mixed-precision savings proving assigning low bitwidth `bl <= bh` to `ll` insensitive layers while keeping `lh` sensitive layers at `bh` saves exact `ll * (bh - bl)` weight bits per parameter block (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Function-Space Sensitivity Mixed-Precision Quantization Bit-Budget Savings) (`0/0/0`):** exact arithmetic audit (`5adc46037d375f77`).
