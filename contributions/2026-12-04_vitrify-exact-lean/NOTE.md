# Vitrify Exact Learning: Gems, Issue 1 (November 2026): Constructive Lean 4 Universal Angluin-Oracle Query Budget proving splitting `tot` exact-learning oracle calls into equivalence queries `eqQ` and membership queries `1 <= memQ` (`eqQ + memQ = tot`) satisfies `eqQ < tot` and `tot - eqQ = memQ`.

- **Original Paper:** Benedict W. J. Irwin, [arXiv:2611.38958](https://arxiv.org/abs/2611.38958)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8c4a3f7cd142bbb1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_vitrify_exact.py`](src/verify_vitrify_exact.py), [`lean/VitrifyExact.lean`](lean/VitrifyExact.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Benedict W. J. Irwin ([arXiv:2611.38958](https://arxiv.org/abs/2611.38958), *Vitrify Exact Learning: Gems, Issue 1 (November 2026)*) study Vitrify Exact Learning: Gems, Issue 1 (November 2026).

## Our Verified Contribution

1. **Universal Angluin-Oracle Query Budget proving splitting `tot` exact-learning oracle calls into equivalence queries `eqQ` and membership queries `1 <= memQ` (`eqQ + memQ = tot`) satisfies `eqQ < tot` and `tot - eqQ = memQ`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Vitrify Exact-Learning Equivalence-vs-Membership Oracle Query Conservation) (Python `0/0/0`, `8c4a3f7cd142bbb1`):** exact-Q/integer verification.
