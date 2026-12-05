# Sweep #6179 — Crucial Role of Hyperfine Resolution in Electronic Bridge Excitation of the $^{229}$Th Nucleus: Constructive Lean 4 Universal Hyperfine Multiplet Span proving doubled nuclear spin `i2` and electronic angular momentum `j2` span `Int.natAbs ((i2 : Int) - (j2 : Int)) <= i2 + j2` with exact triangle-rule width `(i2 + j2) - Int.natAbs ((i2 : Int) - (j2 : Int)) = 2 * min i2 j2`. (`arXiv:2612.05545`)

- **Date (UTC):** 2026-12-05T06:45:36Z
- **Original author(s):** Yan Zhang, Dongni Chen, Wu Wang, Shan-Gui Zhou ([arXiv:2612.05545](https://arxiv.org/abs/2612.05545))
- **Contribution:** `contributions/2026-12-04_th229-hyperf-eb-lean` (#5966)
- **Verification:** Python `0/0/0` (`d333b7efa7e32616`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Hyperfine Multiplet Span proving doubled nuclear spin `i2` and electronic angular momentum `j2` span `Int.natAbs ((i2 : Int) - (j2 : Int)) <= i2 + j2` with exact triangle-rule width `(i2 + j2) - Int.natAbs ((i2 : Int) - (j2 : Int)) = 2 * min i2 j2`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Th-229 Hyperfine Angular-Momentum Coupling Span Identity) (`0/0/0`):** exact arithmetic audit (`d333b7efa7e32616`).
