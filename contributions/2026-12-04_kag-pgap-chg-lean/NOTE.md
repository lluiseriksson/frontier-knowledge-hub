# Precursor pseudogap from charge fluctuations in kagome metals: Constructive Lean 4 Universal Pseudogap Spectral-Weight Conservation proving charge-fluctuation depletion `1 <= dep` (`dep < dos0`) reduces Fermi-level density of states to `dos0 - dep < dos0` with `1 ≤ dos0 - dep` and `(dos0 - dep) + dep = dos0`.

- **Original Paper:** Yuan Tian, Sergey Y. Savrasov, [arXiv:2611.39928](https://arxiv.org/abs/2611.39928)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`de821f826349399b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_kag_pgap_chg.py`](src/verify_kag_pgap_chg.py), [`lean/KagPgapChg.lean`](lean/KagPgapChg.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yuan Tian, Sergey Y. Savrasov ([arXiv:2611.39928](https://arxiv.org/abs/2611.39928), *Precursor pseudogap from charge fluctuations in kagome metals*) study Precursor pseudogap from charge fluctuations in kagome metals.

## Our Verified Contribution

1. **Universal Pseudogap Spectral-Weight Conservation proving charge-fluctuation depletion `1 <= dep` (`dep < dos0`) reduces Fermi-level density of states to `dos0 - dep < dos0` with `1 ≤ dos0 - dep` and `(dos0 - dep) + dep = dos0`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Kagome-Metal Precursor-Pseudogap Fermi-Level Spectral-Weight Depletion) (Python `0/0/0`, `de821f826349399b`):** exact-Q/integer verification.
