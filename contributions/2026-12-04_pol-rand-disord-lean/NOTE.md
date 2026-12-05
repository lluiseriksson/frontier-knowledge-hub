# Light polarization randomization in disordered systems: Constructive Lean 4 Universal Physical Stokes-Vector Bound proving partially polarized Stokes components `s1^2 + s2^2 + s3^2 <= s0^2` decompose total squared intensity exactly into polarized squared norm plus unpolarized deficit `(s1^2 + s2^2 + s3^2) + (s0^2 - (s1^2 + s2^2 + s3^2)) = s0^2`.

- **Original Paper:** Roman S. Puzko, Anton I. Ignatov, Alexander M. Merzlikin, [arXiv:2612.05504](https://arxiv.org/abs/2612.05504)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`258ee3962b7a9fd2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pol_rand_disord.py`](src/verify_pol_rand_disord.py), [`lean/PolRandDisord.lean`](lean/PolRandDisord.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Roman S. Puzko, Anton I. Ignatov, Alexander M. Merzlikin ([arXiv:2612.05504](https://arxiv.org/abs/2612.05504), *Light polarization randomization in disordered systems*) study Light polarization randomization in disordered systems.

## Our Verified Contribution

1. **Universal Physical Stokes-Vector Bound proving partially polarized Stokes components `s1^2 + s2^2 + s3^2 <= s0^2` decompose total squared intensity exactly into polarized squared norm plus unpolarized deficit `(s1^2 + s2^2 + s3^2) + (s0^2 - (s1^2 + s2^2 + s3^2)) = s0^2`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Stokes-Mueller Polarization Randomization Depolarization Deficit) (Python `0/0/0`, `258ee3962b7a9fd2`):** exact-Q/integer verification.
