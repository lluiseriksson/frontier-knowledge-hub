# The Economics of LLM-Driven Program Search: What Model, Method, and Budget Achieve: Constructive Lean 4 Universal Cost-Efficiency Budget Bound proving that if a cheaper model (`cSmall <= cBig`) evaluates `nCand` candidate programs within budget `nCand * cBig <= budget`, it also stays within budget `nCand * cSmall <= budget` with non-negative residual savings `nCand * (cBig - cSmall)`

- **Original Paper:** Tuyen (Harry)Tran, Raffay Hamid, [arXiv:2612.04951](https://arxiv.org/abs/2612.04951)
- **Date (UTC):** 2026-12-04T18:59:47Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`01d6816f21f95e48`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_econ_prog_search.py`](src/verify_econ_prog_search.py), [`lean/EconProgSearch.lean`](lean/EconProgSearch.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tuyen (Harry)Tran, Raffay Hamid ([arXiv:2612.04951](https://arxiv.org/abs/2612.04951), *The Economics of LLM-Driven Program Search: What Model, Method, and Budget Achieve*) study The Economics of LLM-Driven Program Search: What Model, Method, and Budget Achieve.

## Our Verified Contribution

1. **Universal Cost-Efficiency Budget Bound proving that if a cheaper model (`cSmall <= cBig`) evaluates `nCand` candidate programs within budget `nCand * cBig <= budget`, it also stays within budget `nCand * cSmall <= budget` with non-negative residual savings `nCand * (cBig - cSmall)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Economics of LLM-Driven Program Search Budget-Candidate Dominance Bound) (Python `0/0/0`, `01d6816f21f95e48`):** exact-Q/integer verification.
