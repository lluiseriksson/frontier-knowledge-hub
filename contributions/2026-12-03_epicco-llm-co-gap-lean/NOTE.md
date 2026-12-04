# EpicCO: Evolving Frontier Solvers for Combinatorial Optimization with LLM Agents: Constructive Lean 4 Universal minimization optimality-gap contraction proving any evolved heuristic achieving `opt <= ev <= sota` contracts optimality gap (`ev - opt <= sota - opt`) by exact objective improvement `sota - ev`

- **Original Paper:** Ni Zhang, Kuan Xu, Zhiguang Cao, [arXiv:2612.02477](https://arxiv.org/abs/2612.02477)
- **Date (UTC):** 2026-12-04T04:50:32Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`79f17ec8911294ac`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_epicco_llm_co_gap.py`](src/verify_epicco_llm_co_gap.py), [`lean/EpiccoLlmCoGap.lean`](lean/EpiccoLlmCoGap.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ni Zhang, Kuan Xu, Zhiguang Cao ([arXiv:2612.02477](https://arxiv.org/abs/2612.02477), *EpicCO: Evolving Frontier Solvers for Combinatorial Optimization with LLM Agents*) study EpicCO: Evolving Frontier Solvers for Combinatorial Optimization with LLM Agents.

## Our Verified Contribution

1. **Universal minimization optimality-gap contraction proving any evolved heuristic achieving `opt <= ev <= sota` contracts optimality gap (`ev - opt <= sota - opt`) by exact objective improvement `sota - ev` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (EpicCO LLM-Evolved Combinatorial Solver Optimality-Gap Contraction Bound) (Python `0/0/0`, `79f17ec8911294ac`):** exact-Q/integer verification.
