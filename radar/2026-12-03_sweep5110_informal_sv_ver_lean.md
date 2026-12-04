# Sweep #5110 — InFormal: An Open-Source Formal Verifier for SystemVerilog: Constructive Lean 4 Universal SVA-Property Outcome Conservation proving SystemVerilog assertions `nTot` partitioned into formally proved `nPrv`, counterexample-refuted `nCex`, and bounded-only `nBnd` (`nPrv + nCex + nBnd = nTot`) satisfy `nPrv + nCex <= nTot ∧ nTot - (nPrv + nCex) = nBnd` (`arXiv:2612.05161`)

- **Date (UTC):** 2026-12-04T19:00:23Z
- **Original author(s):** Mayur Kubavat ([arXiv:2612.05161](https://arxiv.org/abs/2612.05161))
- **Contribution:** `contributions/2026-12-04_informal-sv-ver-lean` (#4964)
- **Verification:** Python `0/0/0` (`a79e82dedf75b463`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal SVA-Property Outcome Conservation proving SystemVerilog assertions `nTot` partitioned into formally proved `nPrv`, counterexample-refuted `nCex`, and bounded-only `nBnd` (`nPrv + nCex + nBnd = nTot`) satisfy `nPrv + nCex <= nTot ∧ nTot - (nPrv + nCex) = nBnd` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (InFormal Open-Source SystemVerilog Assertion-Verification Partition Conservation) (`0/0/0`):** exact arithmetic audit (`a79e82dedf75b463`).
