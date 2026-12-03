# Effective Gate Voltage as a Framework for Modeling Transient Charge Transport in Electrolyte-Gated Transistors: Constructive Lean 4 Universal EDL capacitive-divider gating-efficiency theorem (`Veff / VG = Cedl / (Cedl + Cch)`)

- **Original Paper:** Keli Fabiana Seidel, Jéssica Nayara Patrzyk, Wesley Astudillo de Oliveira, José Pedro Mansueto Serbena, [arXiv:2612.03772](https://arxiv.org/abs/2612.03772)
- **Date (UTC):** 2026-12-03T21:00:54Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`38fe3b02c369c3e9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_egt_eff_gate_volt.py`](src/verify_egt_eff_gate_volt.py), [`lean/EgtEffGateVolt.lean`](lean/EgtEffGateVolt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Keli Fabiana Seidel, Jéssica Nayara Patrzyk, Wesley Astudillo de Oliveira, José Pedro Mansueto Serbena ([arXiv:2612.03772](https://arxiv.org/abs/2612.03772), *Effective Gate Voltage as a Framework for Modeling Transient Charge Transport in Electrolyte-Gated Transistors*) study Effective Gate Voltage as a Framework for Modeling Transient Charge Transport in Electrolyte-Gated Transistors.

## Our Verified Contribution

1. **Universal EDL capacitive-divider gating-efficiency theorem (`Veff / VG = Cedl / (Cedl + Cch)`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Electrolyte-Gated Transistors: Effective Gate Voltage Capacitive-Divider Theorem) (Python `0/0/0`, `38fe3b02c369c3e9`):** exact-Q/integer verification.
