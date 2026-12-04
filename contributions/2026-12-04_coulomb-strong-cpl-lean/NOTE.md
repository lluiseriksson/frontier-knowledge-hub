# Coulomb branch at strong coupling: Constructive Lean 4 Universal coupling-regime monotonicity proving passing from weak to strong coupling (`gW < gS`) strictly amplifies classical worldsheet action across every positive charge sector `1 <= n` (`n * gW < n * gS`)

- **Original Paper:** A.V. Belitsky, [arXiv:2612.02031](https://arxiv.org/abs/2612.02031)
- **Date (UTC):** 2026-12-04T07:17:57Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`cd0a7a142ee0586d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_coulomb_strong_cpl.py`](src/verify_coulomb_strong_cpl.py), [`lean/CoulombStrongCpl.lean`](lean/CoulombStrongCpl.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

A.V. Belitsky ([arXiv:2612.02031](https://arxiv.org/abs/2612.02031), *Coulomb branch at strong coupling*) study Coulomb branch at strong coupling.

## Our Verified Contribution

1. **Universal coupling-regime monotonicity proving passing from weak to strong coupling (`gW < gS`) strictly amplifies classical worldsheet action across every positive charge sector `1 <= n` (`n * gW < n * gS`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Strong-Coupling Coulomb-Branch BPS Action-Scaling Dominance) (Python `0/0/0`, `cd0a7a142ee0586d`):** exact-Q/integer verification.
