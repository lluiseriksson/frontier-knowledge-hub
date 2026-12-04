# The Budget Decides the Drafter: Cross-Entropy Rates for Speculative Decoding: Constructive Lean 4 Universal Speculative-Decoding Compute-Budget Monotonicity proving that reducing per-token drafter cost `c1 <= c2` across `k` drafted tokens plus fixed target verification cost `cVer` strictly preserves `k * c1 + cVer <= k * c2 + cVer`

- **Original Paper:** Taiheng Pan (The University of Melbourne), [arXiv:2612.04869](https://arxiv.org/abs/2612.04869)
- **Date (UTC):** 2026-12-04T18:59:26Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`13c7a4e30f225d63`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_budget_drafter_sd.py`](src/verify_budget_drafter_sd.py), [`lean/BudgetDrafterSd.lean`](lean/BudgetDrafterSd.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Taiheng Pan (The University of Melbourne) ([arXiv:2612.04869](https://arxiv.org/abs/2612.04869), *The Budget Decides the Drafter: Cross-Entropy Rates for Speculative Decoding*) study The Budget Decides the Drafter: Cross-Entropy Rates for Speculative Decoding.

## Our Verified Contribution

1. **Universal Speculative-Decoding Compute-Budget Monotonicity proving that reducing per-token drafter cost `c1 <= c2` across `k` drafted tokens plus fixed target verification cost `cVer` strictly preserves `k * c1 + cVer <= k * c2 + cVer` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Budget-Driven Speculative-Decoding Drafter-vs-Verifier Cost Dominance) (Python `0/0/0`, `13c7a4e30f225d63`):** exact-Q/integer verification.
