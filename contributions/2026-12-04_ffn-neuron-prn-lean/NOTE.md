# Remove, Compensate, Fold or Factorize? Benchmarking FFN Neuron Pruning in LLMs: Constructive Lean 4 Universal FFN Parameter Reduction proving pruning intermediate width `dP < dF` on hidden dimension `h >= 1` strictly cuts two-projection FFN weights `2 * h * dP < 2 * h * dF` by exact `2 * h * (dF - dP)`

- **Original Paper:** Jose I. Mestre, Alberto Fernández-Hernández, Cristian Pérez-Corral, Vicent Navarro Arroyo, Manuel F. Dolz, Enrique S. Quintana-Ortí, [arXiv:2612.05711](https://arxiv.org/abs/2612.05711)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c666d2778f7880b1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ffn_neuron_prn.py`](src/verify_ffn_neuron_prn.py), [`lean/FfnNeuronPrn.lean`](lean/FfnNeuronPrn.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jose I. Mestre, Alberto Fernández-Hernández, Cristian Pérez-Corral, Vicent Navarro Arroyo, Manuel F. Dolz, Enrique S. Quintana-Ortí ([arXiv:2612.05711](https://arxiv.org/abs/2612.05711), *Remove, Compensate, Fold or Factorize? Benchmarking FFN Neuron Pruning in LLMs*) study Remove, Compensate, Fold or Factorize? Benchmarking FFN Neuron Pruning in LLMs.

## Our Verified Contribution

1. **Universal FFN Parameter Reduction proving pruning intermediate width `dP < dF` on hidden dimension `h >= 1` strictly cuts two-projection FFN weights `2 * h * dP < 2 * h * dF` by exact `2 * h * (dF - dP)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (LLM FFN Neuron-Pruning Up-Down Parameter Footprint Reduction) (Python `0/0/0`, `c666d2778f7880b1`):** exact-Q/integer verification.
