# QUBO Optimization Method for Fault Location in Distribution Networks and Application to Coherent Ising Machine: Constructive Lean 4 Universal QUBO-Ising Spin-Involution Identity proving that mapping any binary fault indicator `x in {0, 1}` (`x = 0 ∨ x = 1`) to Ising spin `s = 2*x - 1` strictly satisfies `s * s = 1 ∧ x * x = x`

- **Original Paper:** Baonan Wang, Jiawei Lu, Dan Zhang, Guodong Chen, Xiaoting Yang, Jiangwei Ju, Yin Ma, [arXiv:2612.05067](https://arxiv.org/abs/2612.05067)
- **Date (UTC):** 2026-12-04T19:00:06Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b4511f76059ce3d7`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_qubo_fault_cim.py`](src/verify_qubo_fault_cim.py), [`lean/QuboFaultCim.lean`](lean/QuboFaultCim.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Baonan Wang, Jiawei Lu, Dan Zhang, Guodong Chen, Xiaoting Yang, Jiangwei Ju, Yin Ma ([arXiv:2612.05067](https://arxiv.org/abs/2612.05067), *QUBO Optimization Method for Fault Location in Distribution Networks and Application to Coherent Ising Machine*) study QUBO Optimization Method for Fault Location in Distribution Networks and Application to Coherent Ising Machine.

## Our Verified Contribution

1. **Universal QUBO-Ising Spin-Involution Identity proving that mapping any binary fault indicator `x in {0, 1}` (`x = 0 ∨ x = 1`) to Ising spin `s = 2*x - 1` strictly satisfies `s * s = 1 ∧ x * x = x` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (QUBO-to-Coherent-Ising-Machine Spin-Binary Bijection & Quadratic Reduction) (Python `0/0/0`, `b4511f76059ce3d7`):** exact-Q/integer verification.
