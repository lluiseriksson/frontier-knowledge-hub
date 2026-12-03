# Learning the Myopic Policy in Restless Bandits with Unknown Markovian Dynamics: Constructive Lean 4 Universal myopic instantaneous-regret theorem (`reg = rstar - ra`, `ra <= rstar`)

- **Original Paper:** Ori Barak, Tomer Gafni, Shai Ginzach, Kobi Cohen, [arXiv:2612.03635](https://arxiv.org/abs/2612.03635)
- **Date (UTC):** 2026-12-03T22:41:17Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e6ffa93f3c187a2f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rmab_myopic_regret.py`](src/verify_rmab_myopic_regret.py), [`lean/RmabMyopicRegret.lean`](lean/RmabMyopicRegret.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ori Barak, Tomer Gafni, Shai Ginzach, Kobi Cohen ([arXiv:2612.03635](https://arxiv.org/abs/2612.03635), *Learning the Myopic Policy in Restless Bandits with Unknown Markovian Dynamics*) study Learning the Myopic Policy in Restless Bandits with Unknown Markovian Dynamics.

## Our Verified Contribution

1. **Universal myopic instantaneous-regret theorem (`reg = rstar - ra`, `ra <= rstar`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Restless Bandits Myopic Policy Learning: Instantaneous Regret Characterization) (Python `0/0/0`, `e6ffa93f3c187a2f`):** exact-Q/integer verification.
