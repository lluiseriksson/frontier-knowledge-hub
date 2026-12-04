# Sweep #4052 — On the interaction of knowledge distillation and network growth: Constructive Lean 4 Universal network-growth additivity proving expanding each of `L` distilled layers from width `w0` by `dw` new neurons adds exact total hidden capacity `L * (w0 + dw) = L * w0 + L * dw` (`arXiv:2612.01595`)

- **Date (UTC):** 2026-12-04T09:45:03Z
- **Original author(s):** Elie Saad, Stéphane Rivaud, Ivan Kharkov ([arXiv:2612.01595](https://arxiv.org/abs/2612.01595))
- **Contribution:** `contributions/2026-12-04_kd-net-growth-cap-lean` (#3952)
- **Verification:** Python `0/0/0` (`14cb9115d77a94f6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal network-growth additivity proving expanding each of `L` distilled layers from width `w0` by `dw` new neurons adds exact total hidden capacity `L * (w0 + dw) = L * w0 + L * dw` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Knowledge-Distillation Progressive Network-Growth Capacity Additivity) (`0/0/0`):** exact arithmetic audit (`14cb9115d77a94f6`).
