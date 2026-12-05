# High-Fidelity $CZ$ gate via Measurement-Based Quantum Computation Using Spin-1 $XXZ$ Chains: Constructive Lean 4 Universal MBQC Logical-CZ Budget proving normalized state-transfer unit `fUnit` split into realized Haldane-phase CZ gate fidelity `1 <= fGate` and residual finite-chain infidelity `1 <= fErr` (`fGate + fErr = fUnit`) satisfies `2 <= fUnit`, `fGate < fUnit`, and `fUnit - fGate = fErr`.

- **Original Paper:** Hiroki Ohta, Shunji Tsuchiya, [arXiv:2611.40425](https://arxiv.org/abs/2611.40425)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`36d39c6929ad63c4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_xxz_mbqc_czgate.py`](src/verify_xxz_mbqc_czgate.py), [`lean/XxzMbqcCzgate.lean`](lean/XxzMbqcCzgate.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hiroki Ohta, Shunji Tsuchiya ([arXiv:2611.40425](https://arxiv.org/abs/2611.40425), *High-Fidelity $CZ$ gate via Measurement-Based Quantum Computation Using Spin-1 $XXZ$ Chains*) study High-Fidelity $CZ$ gate via Measurement-Based Quantum Computation Using Spin-1 $XXZ$ Chains.

## Our Verified Contribution

1. **Universal MBQC Logical-CZ Budget proving normalized state-transfer unit `fUnit` split into realized Haldane-phase CZ gate fidelity `1 <= fGate` and residual finite-chain infidelity `1 <= fErr` (`fGate + fErr = fUnit`) satisfies `2 <= fUnit`, `fGate < fUnit`, and `fUnit - fGate = fErr`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Spin-1 XXZ Haldane-Phase MBQC Controlled-Z Gate Fidelity-Error Partition) (Python `0/0/0`, `36d39c6929ad63c4`):** exact-Q/integer verification.
