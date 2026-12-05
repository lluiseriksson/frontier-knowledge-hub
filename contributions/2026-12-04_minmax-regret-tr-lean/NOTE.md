# Exact transformation of uncertainty sets for minmax regret robust optimization: Constructive Lean 4 Universal Minmax-Regret Decomposition proving scenario-optimal and realized costs `cOpt <= cAct` satisfy `cOpt + (cAct - cOpt) = cAct`, attaining zero regret (`cAct - cOpt = 0`) iff scenario optimality holds (`cOpt = cAct`)

- **Original Paper:** Yannick Becker, Pascal Halffmann, Anita Schöbel, [arXiv:2612.05257](https://arxiv.org/abs/2612.05257)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f65f1fcff9f8777f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_minmax_regret_tr.py`](src/verify_minmax_regret_tr.py), [`lean/MinmaxRegretTr.lean`](lean/MinmaxRegretTr.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yannick Becker, Pascal Halffmann, Anita Schöbel ([arXiv:2612.05257](https://arxiv.org/abs/2612.05257), *Exact transformation of uncertainty sets for minmax regret robust optimization*) study Exact transformation of uncertainty sets for minmax regret robust optimization.

## Our Verified Contribution

1. **Universal Minmax-Regret Decomposition proving scenario-optimal and realized costs `cOpt <= cAct` satisfy `cOpt + (cAct - cOpt) = cAct`, attaining zero regret (`cAct - cOpt = 0`) iff scenario optimality holds (`cOpt = cAct`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Minmax-Regret Robust-Optimization Exact-Regret Characterization) (Python `0/0/0`, `f65f1fcff9f8777f`):** exact-Q/integer verification.
