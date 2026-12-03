# Contract-Enabled Communication for Safe MARL: Constructive Lean 4 Universal List-Induction Broadcast-Masking Token Budget Bound (masked <= raw), Zero-Axiom [] Assume-Guarantee Action-Shield Soundness & 6-Agent Kernel

- **Original Paper:** Omar Adalat, Edwin Hamel-De le Court, Francesco Belardinelli, [arXiv:2612.00538](https://arxiv.org/abs/2612.00538)
- **Date (UTC):** 2026-12-03T15:43:23Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`33448ea78716458d`), Lean 4.36.0 `3/3` (**`2` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_contract_safe_marl.py`](src/verify_contract_safe_marl.py), [`lean/ContractSafeMarl.lean`](lean/ContractSafeMarl.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Omar Adalat, Edwin Hamel-De le Court, and Francesco Belardinelli ([arXiv:2612.00538](https://arxiv.org/abs/2612.00538), *Contract-enabled Communication for Safe Multi-Agent Reinforcement Learning*) introduce two-phase communication-aware contract shielding that masks broadcasts to enforce strict team token budgets and masks physical actions via assume-guarantee contracts.

## Our Verified Contribution

1. **Universal List-Induction Broadcast-Masking Token Budget Bound (`maskedTokens xs <= rawTokens xs`), Zero-Axiom `[]` Assume-Guarantee Action-Shield Soundness & Zero-Axiom `[]` 6-Agent Kernel (`raw = 15 -> masked = 9 <= 10`) (Lean 4 `3/3`, `2` axiom-free `[]`, `0 Classical.choice`):** proves both shielding phases preserve safety and budget.
2. **Exact-Q 6-Agent Broadcast-Masking Audit (Python `0/0/0`):** checks `sum(masked) = 9 <= 10`.
