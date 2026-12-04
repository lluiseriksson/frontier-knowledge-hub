# Sweep #5052 — QUBO Optimization Method for Fault Location in Distribution Networks and Application to Coherent Ising Machine: Constructive Lean 4 Universal QUBO-Ising Spin-Involution Identity proving that mapping any binary fault indicator `x in {0, 1}` (`x = 0 ∨ x = 1`) to Ising spin `s = 2*x - 1` strictly satisfies `s * s = 1 ∧ x * x = x` (`arXiv:2612.05067`)

- **Date (UTC):** 2026-12-04T19:00:06Z
- **Original author(s):** Baonan Wang, Jiawei Lu, Dan Zhang, Guodong Chen, Xiaoting Yang, Jiangwei Ju, Yin Ma ([arXiv:2612.05067](https://arxiv.org/abs/2612.05067))
- **Contribution:** `contributions/2026-12-04_qubo-fault-cim-lean` (#4906)
- **Verification:** Python `0/0/0` (`b4511f76059ce3d7`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal QUBO-Ising Spin-Involution Identity proving that mapping any binary fault indicator `x in {0, 1}` (`x = 0 ∨ x = 1`) to Ising spin `s = 2*x - 1` strictly satisfies `s * s = 1 ∧ x * x = x` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (QUBO-to-Coherent-Ising-Machine Spin-Binary Bijection & Quadratic Reduction) (`0/0/0`):** exact arithmetic audit (`b4511f76059ce3d7`).
