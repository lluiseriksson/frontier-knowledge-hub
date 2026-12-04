# Sweep #4006 — Laying Off Experts: Domain-Conditioned Pruning of Mixture-of-Experts Models: Constructive Lean 4 Universal MoE expert-pruning dominance proving retaining `eKeep < eTot` domain-active experts each of size `1 <= pExp` strictly shrinks total active parameter footprint (`eKeep * pExp < eTot * pExp`) (`arXiv:2612.01722`)

- **Date (UTC):** 2026-12-04T09:44:54Z
- **Original author(s):** Chinmayee Raman, Haolin Yang, Reza Rawassizadeh ([arXiv:2612.01722](https://arxiv.org/abs/2612.01722))
- **Contribution:** `contributions/2026-12-04_layoff-moe-prune-lean` (#3906)
- **Verification:** Python `0/0/0` (`daec5fd137a6e3ac`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal MoE expert-pruning dominance proving retaining `eKeep < eTot` domain-active experts each of size `1 <= pExp` strictly shrinks total active parameter footprint (`eKeep * pExp < eTot * pExp`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Laying-Off-Experts Domain-Conditioned MoE Pruning Dominance) (`0/0/0`):** exact arithmetic audit (`daec5fd137a6e3ac`).
