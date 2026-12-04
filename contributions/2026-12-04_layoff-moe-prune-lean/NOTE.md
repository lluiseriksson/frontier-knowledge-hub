# Laying Off Experts: Domain-Conditioned Pruning of Mixture-of-Experts Models: Constructive Lean 4 Universal MoE expert-pruning dominance proving retaining `eKeep < eTot` domain-active experts each of size `1 <= pExp` strictly shrinks total active parameter footprint (`eKeep * pExp < eTot * pExp`)

- **Original Paper:** Chinmayee Raman, Haolin Yang, Reza Rawassizadeh, [arXiv:2612.01722](https://arxiv.org/abs/2612.01722)
- **Date (UTC):** 2026-12-04T09:44:54Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`daec5fd137a6e3ac`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_layoff_moe_prune.py`](src/verify_layoff_moe_prune.py), [`lean/LayoffMoePrune.lean`](lean/LayoffMoePrune.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Chinmayee Raman, Haolin Yang, Reza Rawassizadeh ([arXiv:2612.01722](https://arxiv.org/abs/2612.01722), *Laying Off Experts: Domain-Conditioned Pruning of Mixture-of-Experts Models*) study Laying Off Experts: Domain-Conditioned Pruning of Mixture-of-Experts Models.

## Our Verified Contribution

1. **Universal MoE expert-pruning dominance proving retaining `eKeep < eTot` domain-active experts each of size `1 <= pExp` strictly shrinks total active parameter footprint (`eKeep * pExp < eTot * pExp`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Laying-Off-Experts Domain-Conditioned MoE Pruning Dominance) (Python `0/0/0`, `daec5fd137a6e3ac`):** exact-Q/integer verification.
