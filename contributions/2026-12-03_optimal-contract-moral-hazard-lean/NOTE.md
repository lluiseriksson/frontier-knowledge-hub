# Optimal Contract Design for Rank-Ordered Gain Functions: Constructive Lean 4 Universal Linear-Contract Optimal Share alpha* = 1/2, Quadratic Best-Response Gap & Zero-Axiom [] 3/4 Welfare / 1/4 Agency-Cost Kernel

- **Original Paper:** Larkin W. Liu, [arXiv:2612.03505](https://arxiv.org/abs/2612.03505)
- **Date (UTC):** 2026-12-03T11:43:38Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`70c5974d556b3eb8`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_optimal_contract_moral_hazard.py`](src/verify_optimal_contract_moral_hazard.py), [`lean/OptimalContractMoralHazard.lean`](lean/OptimalContractMoralHazard.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Larkin W. Liu ([arXiv:2612.03505](https://arxiv.org/abs/2612.03505), *Optimal Contract Design for Rank Ordered Gain Functions with Modular Costs*) characterizes optimal principal-agent contracts for rank-ordered gain functions with modular effort costs.

## Our Verified Contribution

1. **Universal Linear-Contract Optimal Share `alpha* = 1/2` (`alpha(1-alpha) <= 1/4`), Agent Quadratic Best-Response Uniqueness & Zero-Axiom `[]` Moral-Hazard Agency-Cost Kernel (`3/4` Second-Best Welfare, `1/4` Deadweight Loss) (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact principal optimality and agency-cost split.
2. **Principal-Agent Moral-Hazard Grid, First-Best vs Second-Best Welfare & Modular Subset-Effort Contract Audit (Python `0/0/0`):** certifies exact optimal linear contracts and modular-cost equilibria.
