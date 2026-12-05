# A hybrid magnon-optical quantum system in a stoichiometric erbium antiferromagnet: Constructive Lean 4 Universal High-Cooperativity Margin proving magnon-optical coupling `kMag * kOpt < g^2` guarantees strictly positive cooperativity surplus `1 <= g * g - kMag * kOpt` and exact balance `kMag * kOpt + (g * g - kMag * kOpt) = g * g`.

- **Original Paper:** Matt Shmukler, Mulundano Machiya, Bartek Fecko, Haitao Zhang, Tian Zhong, [arXiv:2612.04508](https://arxiv.org/abs/2612.04508)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1b05238071771fdb`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_er_afm_magopt.py`](src/verify_er_afm_magopt.py), [`lean/ErAfmMagopt.lean`](lean/ErAfmMagopt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Matt Shmukler, Mulundano Machiya, Bartek Fecko, Haitao Zhang, Tian Zhong ([arXiv:2612.04508](https://arxiv.org/abs/2612.04508), *A hybrid magnon-optical quantum system in a stoichiometric erbium antiferromagnet*) study A hybrid magnon-optical quantum system in a stoichiometric erbium antiferromagnet.

## Our Verified Contribution

1. **Universal High-Cooperativity Margin proving magnon-optical coupling `kMag * kOpt < g^2` guarantees strictly positive cooperativity surplus `1 <= g * g - kMag * kOpt` and exact balance `kMag * kOpt + (g * g - kMag * kOpt) = g * g`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Erbium Antiferromagnet Magnon-Optical Strong-Cooperativity Criterion) (Python `0/0/0`, `1b05238071771fdb`):** exact-Q/integer verification.
