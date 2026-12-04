# Recoverability-Constrained Reach-Avoid Reinforcement Learning (R3L): Constructive Lean 4 Universal Recoverable-Safe Set Monotonicity proving `nRec <= nSafe` and `nSafe <= nState` enforce `nRec <= nState ∧ nSafe - nRec <= nState - nRec`

- **Original Paper:** George Nehma, Madhur Tiwari, [arXiv:2612.00249](https://arxiv.org/abs/2612.00249)
- **Date (UTC):** 2026-12-04T12:06:21Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ccde16d352ab9360`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_r3l_reach_avoid.py`](src/verify_r3l_reach_avoid.py), [`lean/R3lReachAvoid.lean`](lean/R3lReachAvoid.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

George Nehma, Madhur Tiwari ([arXiv:2612.00249](https://arxiv.org/abs/2612.00249), *Recoverability-Constrained Reach-Avoid Reinforcement Learning (R3L)*) study Recoverability-Constrained Reach-Avoid Reinforcement Learning (R3L).

## Our Verified Contribution

1. **Universal Recoverable-Safe Set Monotonicity proving `nRec <= nSafe` and `nSafe <= nState` enforce `nRec <= nState ∧ nSafe - nRec <= nState - nRec` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (R3L Recoverability-Constrained Safe-Set Inclusion Chain) (Python `0/0/0`, `ccde16d352ab9360`):** exact-Q/integer verification.
