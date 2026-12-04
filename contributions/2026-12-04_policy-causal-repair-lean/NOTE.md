# Policy-Constrained Causal Repair for Tool-Using Agents: Constructive Lean 4 Universal Complete Causal Repair Identity proving zero post-repair violations `vAfter = 0` under `vAfter + vFixed = vBefore` enforces `vFixed = vBefore`

- **Original Paper:** Vikash Singh, Debargha Ganguly, Weicong Chen, Aman Goel, Yanyan Zhang, Mohsen Hariri, [arXiv:2612.00565](https://arxiv.org/abs/2612.00565)
- **Date (UTC):** 2026-12-04T12:05:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f48355a5566258ea`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_policy_causal_repair.py`](src/verify_policy_causal_repair.py), [`lean/PolicyCausalRepair.lean`](lean/PolicyCausalRepair.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Vikash Singh, Debargha Ganguly, Weicong Chen, Aman Goel, Yanyan Zhang, Mohsen Hariri ([arXiv:2612.00565](https://arxiv.org/abs/2612.00565), *Policy-Constrained Causal Repair for Tool-Using Agents*) study Policy-Constrained Causal Repair for Tool-Using Agents.

## Our Verified Contribution

1. **Universal Complete Causal Repair Identity proving zero post-repair violations `vAfter = 0` under `vAfter + vFixed = vBefore` enforces `vFixed = vBefore` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Policy-Constrained Causal Repair Conservation Identity) (Python `0/0/0`, `f48355a5566258ea`):** exact-Q/integer verification.
