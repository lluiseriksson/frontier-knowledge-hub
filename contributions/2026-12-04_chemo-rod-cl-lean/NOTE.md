# Chemotaxis-induced clustering of self-propelled rods: Constructive Lean 4 Universal Active-Rod Aggregation Balance proving partitioning `tot` chemotactic rods into dense clusters `cl` and free gas-phase rods `1 <= free` (`cl + free = tot`) yields `cl < tot` and `tot - cl = free`.

- **Original Paper:** Shun Sakurai, Nariya Uchida, [arXiv:2611.39916](https://arxiv.org/abs/2611.39916)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`71bb682effd5f26d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_chemo_rod_cl.py`](src/verify_chemo_rod_cl.py), [`lean/ChemoRodCl.lean`](lean/ChemoRodCl.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Shun Sakurai, Nariya Uchida ([arXiv:2611.39916](https://arxiv.org/abs/2611.39916), *Chemotaxis-induced clustering of self-propelled rods*) study Chemotaxis-induced clustering of self-propelled rods.

## Our Verified Contribution

1. **Universal Active-Rod Aggregation Balance proving partitioning `tot` chemotactic rods into dense clusters `cl` and free gas-phase rods `1 <= free` (`cl + free = tot`) yields `cl < tot` and `tot - cl = free`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Chemotactic Self-Propelled-Rod Clustered-vs-Free Population Conservation) (Python `0/0/0`, `71bb682effd5f26d`):** exact-Q/integer verification.
