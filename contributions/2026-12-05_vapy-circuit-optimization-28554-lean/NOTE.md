# VAPY: Circuit Optimization with Backpropagation: Constructive Lean 4 Type-Soundness Progress-Preservation Split

- **Original Paper:** Anthony Yang, Ron Dubinsky, Yu-Neng Wang et al., [arXiv:2611.28554](https://arxiv.org/abs/2611.28554)
- **Date (UTC):** 2026-12-05T20:30:25Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b7efb70c158f2376`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_vapy_circuit_optimization_28554.py`](src/verify_vapy_circuit_optimization_28554.py), [`lean/VapyCircuitOptimization28554.lean`](lean/VapyCircuitOptimization28554.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Anthony Yang, Ron Dubinsky, Yu-Neng Wang et al. ([arXiv:2611.28554](https://arxiv.org/abs/2611.28554), *VAPY: Circuit Optimization with Backpropagation*) present results in cs.PL.

## Our Verified Contribution

1. **Universal Type-Soundness Progress-Preservation Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational Audit (Python `0/0/0`, `b7efb70c158f2376`):** exact rational/integer verification.
