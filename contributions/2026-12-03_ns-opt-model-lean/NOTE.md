# Neuro-Symbolic Verification and Refinement for LLM-Based Optimisation Modelling: Constructive Lean 4 Universal symbolic-verification criterion proving under `cPass + cViol = C`, zero violated mathematical constraints (`cViol = 0`) holds IFF every constraint in the LLM-generated optimization model is certified (`cPass = C`)

- **Original Paper:** Pivithuru Thejan Amarasinghe, Su Nguyen, Yuan Sun, Damminda Alahakoon, [arXiv:2612.02965](https://arxiv.org/abs/2612.02965)
- **Date (UTC):** 2026-12-04T04:51:29Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`82868eee66f479c4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ns_opt_model.py`](src/verify_ns_opt_model.py), [`lean/NsOptModel.lean`](lean/NsOptModel.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Pivithuru Thejan Amarasinghe, Su Nguyen, Yuan Sun, Damminda Alahakoon ([arXiv:2612.02965](https://arxiv.org/abs/2612.02965), *Neuro-Symbolic Verification and Refinement for LLM-Based Optimisation Modelling*) study Neuro-Symbolic Verification and Refinement for LLM-Based Optimisation Modelling.

## Our Verified Contribution

1. **Universal symbolic-verification criterion proving under `cPass + cViol = C`, zero violated mathematical constraints (`cViol = 0`) holds IFF every constraint in the LLM-generated optimization model is certified (`cPass = C`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Neuro-Symbolic Optimization Modelling Zero-Violation Feasibility Equivalence) (Python `0/0/0`, `82868eee66f479c4`):** exact-Q/integer verification.
