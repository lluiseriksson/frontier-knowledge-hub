# CADAgentBench: Benchmarking LLM Agents on End-to-End Mechanical Engineering Workflows: Constructive Lean 4 Universal Bilateral CAD Tolerance Equivalence proving for nominal dimension `nom`, tolerance `tol >= 0`, and part measurement `x` in `Int`, bilateral containment `nom - tol <= x ∧ x <= nom + tol` holds if and only if absolute deviation obeys `Int.natAbs (x - nom) <= Int.toNat tol`

- **Original Paper:** Jiale Liu, Guanguan Ke, Shaokun Zhang, Xinchen Zhang, Huazheng Wang, Qingyun Wu, [arXiv:2612.06015](https://arxiv.org/abs/2612.06015)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4201537c924674b7`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cadagent_bench.py`](src/verify_cadagent_bench.py), [`lean/CadagentBench.lean`](lean/CadagentBench.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jiale Liu, Guanguan Ke, Shaokun Zhang, Xinchen Zhang, Huazheng Wang, Qingyun Wu ([arXiv:2612.06015](https://arxiv.org/abs/2612.06015), *CADAgentBench: Benchmarking LLM Agents on End-to-End Mechanical Engineering Workflows*) study CADAgentBench: Benchmarking LLM Agents on End-to-End Mechanical Engineering Workflows.

## Our Verified Contribution

1. **Universal Bilateral CAD Tolerance Equivalence proving for nominal dimension `nom`, tolerance `tol >= 0`, and part measurement `x` in `Int`, bilateral containment `nom - tol <= x ∧ x <= nom + tol` holds if and only if absolute deviation obeys `Int.natAbs (x - nom) <= Int.toNat tol` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (CADAgentBench Mechanical Bilateral Tolerance-Band Equivalence) (Python `0/0/0`, `4201537c924674b7`):** exact-Q/integer verification.
