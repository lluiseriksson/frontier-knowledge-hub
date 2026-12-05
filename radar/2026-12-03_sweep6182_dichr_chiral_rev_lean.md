# Sweep #6182 — Structured light reverses optical activity through control of dichroic scattering: Constructive Lean 4 Universal Circular-Dichroism Contrast proving left/right circularly scattered intensities `(iL, iR)` satisfy `min iL iR + Int.natAbs ((iL : Int) - (iR : Int)) = max iL iR`, achieving achiral null response iff `iL = iR`. (`arXiv:2612.05694`)

- **Date (UTC):** 2026-12-05T06:45:36Z
- **Original author(s):** Paula L. Lalaguna, Shun Hashiyada, Kayn A. Forbes, Niclas Westerberg, Jörg B. Götte, Stephen M. Barnett, Yoshito Y. Tanaka, Malcolm Kadodwala ([arXiv:2612.05694](https://arxiv.org/abs/2612.05694))
- **Contribution:** `contributions/2026-12-04_dichr-chiral-rev-lean` (#5969)
- **Verification:** Python `0/0/0` (`d9fa400ce10d6364`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Circular-Dichroism Contrast proving left/right circularly scattered intensities `(iL, iR)` satisfy `min iL iR + Int.natAbs ((iL : Int) - (iR : Int)) = max iL iR`, achieving achiral null response iff `iL = iR`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Structured-Light Dichroic Scattering Chiral Dissymmetry Identity) (`0/0/0`):** exact arithmetic audit (`d9fa400ce10d6364`).
