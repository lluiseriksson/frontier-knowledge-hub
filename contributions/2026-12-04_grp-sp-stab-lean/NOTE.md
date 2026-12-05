# The Limits of Stability under Group Strategy-Proofness: Constructive Lean 4 Universal Non-Empty Coalition Dominance proving for `2 <= n` market participants, non-empty manipulating coalitions `2^n - 1` strictly outnumber single-agent deviations `n < 2^n - 1` (since `2^n >= n + 2` for `n >= 2`).

- **Original Paper:** Keita Kuwahara, Tohya Sugano, [arXiv:2612.04968](https://arxiv.org/abs/2612.04968)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`98612d93f523116a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_grp_sp_stab.py`](src/verify_grp_sp_stab.py), [`lean/GrpSpStab.lean`](lean/GrpSpStab.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Keita Kuwahara, Tohya Sugano ([arXiv:2612.04968](https://arxiv.org/abs/2612.04968), *The Limits of Stability under Group Strategy-Proofness*) study The Limits of Stability under Group Strategy-Proofness.

## Our Verified Contribution

1. **Universal Non-Empty Coalition Dominance proving for `2 <= n` market participants, non-empty manipulating coalitions `2^n - 1` strictly outnumber single-agent deviations `n < 2^n - 1` (since `2^n >= n + 2` for `n >= 2`). (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Group Strategy-Proofness Coalition-Count Dominance over Individual Agents) (Python `0/0/0`, `98612d93f523116a`):** exact-Q/integer verification.
