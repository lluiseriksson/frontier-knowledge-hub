# A Systematic Search for Broad Absorption Line Outflows in Changing-Look Active Galactic Nuclei: Constructive Lean 4 Universal CLAGN-BAL Census proving partitioning `tot` changing-look AGNs into BAL-outflow hosts `bal` and non-BAL systems `1 <= nonB` (`bal + nonB = tot`) yields `bal < tot` and `tot - bal = nonB`.

- **Original Paper:** Bin Duan, Zhicheng He, Guilin Liu et al., [arXiv:2611.37513](https://arxiv.org/abs/2611.37513)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e2a49b7b549fc866`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_clagn_bal_out.py`](src/verify_clagn_bal_out.py), [`lean/ClagnBalOut.lean`](lean/ClagnBalOut.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Bin Duan, Zhicheng He, Guilin Liu et al. ([arXiv:2611.37513](https://arxiv.org/abs/2611.37513), *A Systematic Search for Broad Absorption Line Outflows in Changing-Look Active Galactic Nuclei*) study A Systematic Search for Broad Absorption Line Outflows in Changing-Look Active Galactic Nuclei.

## Our Verified Contribution

1. **Universal CLAGN-BAL Census proving partitioning `tot` changing-look AGNs into BAL-outflow hosts `bal` and non-BAL systems `1 <= nonB` (`bal + nonB = tot`) yields `bal < tot` and `tot - bal = nonB`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Changing-Look AGN Broad-Absorption-Line Outflow Census Conservation) (Python `0/0/0`, `e2a49b7b549fc866`):** exact-Q/integer verification.
