# Rationality-Agnostic Reinforcement Learning for Quantal Stackelberg Equilibrium: Minimax Regret and Adaptation: Constructive Lean 4 Universal Stackelberg Commitment-Advantage Conservation proving Stackelberg value `uNash + adv = uStack` guarantees `uNash <= uStack ∧ uStack - uNash = adv`

- **Original Paper:** Weizheng Zhang, [arXiv:2612.04752](https://arxiv.org/abs/2612.04752)
- **Date (UTC):** 2026-12-04T18:59:05Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e82edce780710da1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_quantal_stack.py`](src/verify_quantal_stack.py), [`lean/QuantalStack.lean`](lean/QuantalStack.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Weizheng Zhang ([arXiv:2612.04752](https://arxiv.org/abs/2612.04752), *Rationality-Agnostic Reinforcement Learning for Quantal Stackelberg Equilibrium: Minimax Regret and Adaptation*) study Rationality-Agnostic Reinforcement Learning for Quantal Stackelberg Equilibrium: Minimax Regret and Adaptation.

## Our Verified Contribution

1. **Universal Stackelberg Commitment-Advantage Conservation proving Stackelberg value `uNash + adv = uStack` guarantees `uNash <= uStack ∧ uStack - uNash = adv` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Quantal Stackelberg Leader-Commitment Utility Dominance Bound) (Python `0/0/0`, `e82edce780710da1`):** exact-Q/integer verification.
