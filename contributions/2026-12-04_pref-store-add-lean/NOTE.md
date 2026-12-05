# Modeling Preferential Store Openings and Closings with Additively Consistent Industry Interactions: Constructive Lean 4 Universal Retail-Turnover Conservation proving when store openings `opens` strictly exceed closings `1 <= closes` (`closes < opens`), net district growth `opens - closes` satisfies `1 ≤ opens - closes`, `opens - closes < opens`, and `(opens - closes) + closes = opens`.

- **Original Paper:** Koutarou Tamura, [arXiv:2611.39218](https://arxiv.org/abs/2611.39218)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`96c4351f5dbe79cb`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pref_store_add.py`](src/verify_pref_store_add.py), [`lean/PrefStoreAdd.lean`](lean/PrefStoreAdd.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Koutarou Tamura ([arXiv:2611.39218](https://arxiv.org/abs/2611.39218), *Modeling Preferential Store Openings and Closings with Additively Consistent Industry Interactions*) study Modeling Preferential Store Openings and Closings with Additively Consistent Industry Interactions.

## Our Verified Contribution

1. **Universal Retail-Turnover Conservation proving when store openings `opens` strictly exceed closings `1 <= closes` (`closes < opens`), net district growth `opens - closes` satisfies `1 ≤ opens - closes`, `opens - closes < opens`, and `(opens - closes) + closes = opens`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Additively-Consistent Store Opening-Closing Net-Expansion Identity) (Python `0/0/0`, `96c4351f5dbe79cb`):** exact-Q/integer verification.
