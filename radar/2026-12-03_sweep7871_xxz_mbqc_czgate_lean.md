# Sweep #7871 — High-Fidelity $CZ$ gate via Measurement-Based Quantum Computation Using Spin-1 $XXZ$ Chains: Constructive Lean 4 Universal MBQC Logical-CZ Budget proving normalized state-transfer unit `fUnit` split into realized Haldane-phase CZ gate fidelity `1 <= fGate` and residual finite-chain infidelity `1 <= fErr` (`fGate + fErr = fUnit`) satisfies `2 <= fUnit`, `fGate < fUnit`, and `fUnit - fGate = fErr`. (`arXiv:2611.40425`)

- **Date (UTC):** 2026-12-05T15:13:18Z
- **Original author(s):** Hiroki Ohta, Shunji Tsuchiya ([arXiv:2611.40425](https://arxiv.org/abs/2611.40425))
- **Contribution:** `contributions/2026-12-04_xxz-mbqc-czgate-lean` (#7603)
- **Verification:** Python `0/0/0` (`36d39c6929ad63c4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal MBQC Logical-CZ Budget proving normalized state-transfer unit `fUnit` split into realized Haldane-phase CZ gate fidelity `1 <= fGate` and residual finite-chain infidelity `1 <= fErr` (`fGate + fErr = fUnit`) satisfies `2 <= fUnit`, `fGate < fUnit`, and `fUnit - fGate = fErr`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Spin-1 XXZ Haldane-Phase MBQC Controlled-Z Gate Fidelity-Error Partition) (`0/0/0`):** exact arithmetic audit (`36d39c6929ad63c4`).
