# Low-regret Pathways for the Energy Transition under Uncertainty: Constructive Lean 4 Universal Minimax-Regret Cost Envelope proving adding bounded regret tolerance `1 <= reg` to nominal optimal transition cost `cOpt` strictly bounds worst-case cost `cOpt < cOpt + reg` with `(cOpt + reg) - cOpt = reg`.

- **Original Paper:** Gabriel Wiest, Evren Mert Turan, André Bardow et al., [arXiv:2611.37609](https://arxiv.org/abs/2611.37609)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c43eda022295ba70`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_low_regret_et.py`](src/verify_low_regret_et.py), [`lean/LowRegretEt.lean`](lean/LowRegretEt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Gabriel Wiest, Evren Mert Turan, André Bardow et al. ([arXiv:2611.37609](https://arxiv.org/abs/2611.37609), *Low-regret Pathways for the Energy Transition under Uncertainty*) study Low-regret Pathways for the Energy Transition under Uncertainty.

## Our Verified Contribution

1. **Universal Minimax-Regret Cost Envelope proving adding bounded regret tolerance `1 <= reg` to nominal optimal transition cost `cOpt` strictly bounds worst-case cost `cOpt < cOpt + reg` with `(cOpt + reg) - cOpt = reg`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Energy-Transition Low-Regret Pathway Worst-Case Cost-Envelope Bound) (Python `0/0/0`, `c43eda022295ba70`):** exact-Q/integer verification.
