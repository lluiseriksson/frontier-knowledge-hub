# Sweep #6194 — RPM-GPT: Learning explicit rock-physics models from elastic observations: Constructive Lean 4 Universal P-Wave vs S-Wave Modulus Inequality proving positive bulk modulus `1 <= kBulk` and shear modulus `1 <= gShear` guarantee scaled P-wave modulus `3 * kBulk + 4 * gShear` strictly dominates `3 * gShear` (`3 * gShear < 3 * kBulk + 4 * gShear`, i.e., `Vp^2 > Vs^2`) with exact gap `3 * kBulk + gShear`. (`arXiv:2612.05964`)

- **Date (UTC):** 2026-12-05T06:45:36Z
- **Original author(s):** Fansheng Xiong, Jiawei Liu ([arXiv:2612.05964](https://arxiv.org/abs/2612.05964))
- **Contribution:** `contributions/2026-12-04_rpmgpt-rock-el-lean` (#5981)
- **Verification:** Python `0/0/0` (`a7d0beeed690b277`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal P-Wave vs S-Wave Modulus Inequality proving positive bulk modulus `1 <= kBulk` and shear modulus `1 <= gShear` guarantee scaled P-wave modulus `3 * kBulk + 4 * gShear` strictly dominates `3 * gShear` (`3 * gShear < 3 * kBulk + 4 * gShear`, i.e., `Vp^2 > Vs^2`) with exact gap `3 * kBulk + gShear`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Isotropic Elastic Rock-Physics P-Wave Modulus Dominance) (`0/0/0`):** exact arithmetic audit (`a7d0beeed690b277`).
