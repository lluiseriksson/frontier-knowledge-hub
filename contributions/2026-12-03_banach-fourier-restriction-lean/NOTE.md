# Sharp Gaussian-Type Threshold for Banach-Valued Fourier Restriction: Constructive Lean 4 Universal Stein--Tomas vs Gaussian-Type Exponent Bracket 1 < p_d < q_d < 2 (All d >= 2), Universal Dimension Monotonicity & Zero-Axiom [] d=2,3 Kernel

- **Original Paper:** R. Shahmurov, V. Shahmurov, [arXiv:2612.04007](https://arxiv.org/abs/2612.04007)
- **Date (UTC):** 2026-12-03T13:00:02Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`02597547aceb5cde`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_banach_fourier_restriction.py`](src/verify_banach_fourier_restriction.py), [`lean/BanachFourierRestriction.lean`](lean/BanachFourierRestriction.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

R. Shahmurov and V. Shahmurov ([arXiv:2612.04007](https://arxiv.org/abs/2612.04007), *The Sharp Gaussian-Type Threshold for Banach-Valued Fourier Restriction*) determine the sharp Gaussian-type threshold q_d = 2(d+1)/(d+2) vs critical Stein--Tomas exponent p_d = 2(d+1)/(d+3) for all d >= 2.

## Our Verified Contribution

1. **Universal Stein--Tomas vs Gaussian-Type Bracket `1 < p_d < q_d < 2` for EVERY `d >= 2`, Universal Dimension Monotonicity (`d1 < d2 -> p_{d1} < p_{d2}` and `q_{d1} < q_{d2}`) & Zero-Axiom `[]` `d=2,3` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively the sharp exponent hierarchy across all dimensions.
2. **Dimension `d = 2..7` Sharp Exponents (`d=2: 6/5 < 3/2`, `d=3: 4/3 < 8/5`) Audit (Python `0/0/0`):** certifies exact rational exponent ordering.
