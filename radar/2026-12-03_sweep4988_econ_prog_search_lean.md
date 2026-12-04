# Sweep #4988 — The Economics of LLM-Driven Program Search: What Model, Method, and Budget Achieve: Constructive Lean 4 Universal Cost-Efficiency Budget Bound proving that if a cheaper model (`cSmall <= cBig`) evaluates `nCand` candidate programs within budget `nCand * cBig <= budget`, it also stays within budget `nCand * cSmall <= budget` with non-negative residual savings `nCand * (cBig - cSmall)` (`arXiv:2612.04951`)

- **Date (UTC):** 2026-12-04T18:59:47Z
- **Original author(s):** Tuyen (Harry)Tran, Raffay Hamid ([arXiv:2612.04951](https://arxiv.org/abs/2612.04951))
- **Contribution:** `contributions/2026-12-04_econ-prog-search-lean` (#4842)
- **Verification:** Python `0/0/0` (`01d6816f21f95e48`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Cost-Efficiency Budget Bound proving that if a cheaper model (`cSmall <= cBig`) evaluates `nCand` candidate programs within budget `nCand * cBig <= budget`, it also stays within budget `nCand * cSmall <= budget` with non-negative residual savings `nCand * (cBig - cSmall)` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Economics of LLM-Driven Program Search Budget-Candidate Dominance Bound) (`0/0/0`):** exact arithmetic audit (`01d6816f21f95e48`).
