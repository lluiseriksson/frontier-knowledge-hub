# Search for fractionally charged particles with the IceCube Neutrino Observatory: Constructive Lean 4 Universal fractional-charge window theorem proving any charge `q = p / d` (`d >= 1`) in the IceCube search band `[1/3, 2/3]` (`d <= 3*p ∧ 3*p <= 2*d`) is strictly positive and strictly sub-elementary (`0 < p ∧ p < d`)

- **Original Paper:** Alexander Sandrock, for the IceCube collaboration, [arXiv:2612.02514](https://arxiv.org/abs/2612.02514)
- **Date (UTC):** 2026-12-04T04:50:29Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`863fc1cec6d12c73`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_icecube_frac_charge.py`](src/verify_icecube_frac_charge.py), [`lean/IcecubeFracCharge.lean`](lean/IcecubeFracCharge.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Alexander Sandrock, for the IceCube collaboration ([arXiv:2612.02514](https://arxiv.org/abs/2612.02514), *Search for fractionally charged particles with the IceCube Neutrino Observatory*) study Search for fractionally charged particles with the IceCube Neutrino Observatory.

## Our Verified Contribution

1. **Universal fractional-charge window theorem proving any charge `q = p / d` (`d >= 1`) in the IceCube search band `[1/3, 2/3]` (`d <= 3*p ∧ 3*p <= 2*d`) is strictly positive and strictly sub-elementary (`0 < p ∧ p < d`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (IceCube Fractionally Charged Particle Sub-Elementary Window Bound) (Python `0/0/0`, `863fc1cec6d12c73`):** exact-Q/integer verification.
