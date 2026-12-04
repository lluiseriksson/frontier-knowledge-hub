# Diagnosing State Validity in Agent-Generated Code: Constructive Lean 4 Universal State-Validity Soundness Equivalence proving across `val + viol = tot` executed agent-code transitions, full state soundness (`val = tot`) holds if and only if invariant violations vanish (`viol = 0`)

- **Original Paper:** Abhishek Kaushik, Jordan Feldstein, Dalila Pîrvu, Krishnendu Ray, Leo Tsourides, [arXiv:2612.05893](https://arxiv.org/abs/2612.05893)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`39dd9354827fb29f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_code_state_val.py`](src/verify_code_state_val.py), [`lean/CodeStateVal.lean`](lean/CodeStateVal.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Abhishek Kaushik, Jordan Feldstein, Dalila Pîrvu, Krishnendu Ray, Leo Tsourides ([arXiv:2612.05893](https://arxiv.org/abs/2612.05893), *Diagnosing State Validity in Agent-Generated Code*) study Diagnosing State Validity in Agent-Generated Code.

## Our Verified Contribution

1. **Universal State-Validity Soundness Equivalence proving across `val + viol = tot` executed agent-code transitions, full state soundness (`val = tot`) holds if and only if invariant violations vanish (`viol = 0`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Agent-Generated Code Execution-State Validity Partition) (Python `0/0/0`, `39dd9354827fb29f`):** exact-Q/integer verification.
