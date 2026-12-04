# Sweep #5486 — Remove, Compensate, Fold or Factorize? Benchmarking FFN Neuron Pruning in LLMs: Constructive Lean 4 Universal FFN Parameter Reduction proving pruning intermediate width `dP < dF` on hidden dimension `h >= 1` strictly cuts two-projection FFN weights `2 * h * dP < 2 * h * dF` by exact `2 * h * (dF - dP)` (`arXiv:2612.05711`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Jose I. Mestre, Alberto Fernández-Hernández, Cristian Pérez-Corral, Vicent Navarro Arroyo, Manuel F. Dolz, Enrique S. Quintana-Ortí ([arXiv:2612.05711](https://arxiv.org/abs/2612.05711))
- **Contribution:** `contributions/2026-12-04_ffn-neuron-prn-lean` (#5322)
- **Verification:** Python `0/0/0` (`c666d2778f7880b1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal FFN Parameter Reduction proving pruning intermediate width `dP < dF` on hidden dimension `h >= 1` strictly cuts two-projection FFN weights `2 * h * dP < 2 * h * dF` by exact `2 * h * (dF - dP)` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (LLM FFN Neuron-Pruning Up-Down Parameter Footprint Reduction) (`0/0/0`):** exact arithmetic audit (`c666d2778f7880b1`).
