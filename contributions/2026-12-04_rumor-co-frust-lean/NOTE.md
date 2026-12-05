# Cooperation and frustration in the co-propagation of conflicting rumors on networks: Constructive Lean 4 Universal Two-Rumor Network Partition proving splitting `tot` nodes into rumor-1 adopters `r1`, rumor-2 adopters `r2`, and remaining susceptibles `1 <= s` (`r1 + r2 + s = tot`) satisfies `r1 + r2 < tot` and `tot - (r1 + r2) = s`.

- **Original Paper:** Favio Di Ciocco, Lucio Lorenzo Garcia, Silvio Costa Ferreira et al., [arXiv:2611.41305](https://arxiv.org/abs/2611.41305)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6018638480093dc6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rumor_co_frust.py`](src/verify_rumor_co_frust.py), [`lean/RumorCoFrust.lean`](lean/RumorCoFrust.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Favio Di Ciocco, Lucio Lorenzo Garcia, Silvio Costa Ferreira et al. ([arXiv:2611.41305](https://arxiv.org/abs/2611.41305), *Cooperation and frustration in the co-propagation of conflicting rumors on networks*) study Cooperation and frustration in the co-propagation of conflicting rumors on networks.

## Our Verified Contribution

1. **Universal Two-Rumor Network Partition proving splitting `tot` nodes into rumor-1 adopters `r1`, rumor-2 adopters `r2`, and remaining susceptibles `1 <= s` (`r1 + r2 + s = tot`) satisfies `r1 + r2 < tot` and `tot - (r1 + r2) = s`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Conflicting-Rumor Network Co-Propagation Population Conservation) (Python `0/0/0`, `6018638480093dc6`):** exact-Q/integer verification.
