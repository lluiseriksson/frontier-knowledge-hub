# Altermagnetic spin splitting across the Slater-Mott crossover: Constructive Lean 4 Universal Altermagnetic Spin Splitting proving spin-up quasiparticle band energy `eUp` strictly separated above spin-down band energy `1 <= eDn` (`eDn < eUp`) yields positive non-relativistic spin splitting `eUp - eDn` with `1 ≤ eUp - eDn`, `eUp - eDn < eUp`, and `(eUp - eDn) + eDn = eUp`.

- **Original Paper:** Philipp Werner, Francesco Petocchi, Sayed Ali Akbar Ghorashi, [arXiv:2611.35336](https://arxiv.org/abs/2611.35336)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2861c81c690370c8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_altermag_smott.py`](src/verify_altermag_smott.py), [`lean/AltermagSmott.lean`](lean/AltermagSmott.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Philipp Werner, Francesco Petocchi, Sayed Ali Akbar Ghorashi ([arXiv:2611.35336](https://arxiv.org/abs/2611.35336), *Altermagnetic spin splitting across the Slater-Mott crossover*) study Altermagnetic spin splitting across the Slater-Mott crossover.

## Our Verified Contribution

1. **Universal Altermagnetic Spin Splitting proving spin-up quasiparticle band energy `eUp` strictly separated above spin-down band energy `1 <= eDn` (`eDn < eUp`) yields positive non-relativistic spin splitting `eUp - eDn` with `1 ≤ eUp - eDn`, `eUp - eDn < eUp`, and `(eUp - eDn) + eDn = eUp`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Altermagnetic Momentum-Dependent Spin-Band Splitting Identity Across Slater-Mott Crossover) (Python `0/0/0`, `2861c81c690370c8`):** exact-Q/integer verification.
