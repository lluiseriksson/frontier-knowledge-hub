# Three-Well Elastic p-Energy Scaling Laws: Constructive Lean 4 Universal Two-Sided Singular-Perturbation Scaling Sandwich (0 < c*eps^k <= C*eps^k) & Strict Monotone Decay in Exponent k + Zero-Axiom [] Kernel

- **Original Paper:** Timo Hofmann, Lennart Machill, Angkana Ruland, [arXiv:2612.03823](https://arxiv.org/abs/2612.03823)
- **Date (UTC):** 2026-12-03T15:43:21Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ffafeea5d095ac6b`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_three_well_elastic_scaling.py`](src/verify_three_well_elastic_scaling.py), [`lean/ThreeWellElasticScaling.lean`](lean/ThreeWellElasticScaling.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Timo Hofmann, Lennart Machill, and Angkana Ruland ([arXiv:2612.03823](https://arxiv.org/abs/2612.03823), *On energy scaling laws for singular perturbation problems with three-well elastic p-energies without gauges*) establish sharp matching lower and upper singular-perturbation energy scaling bounds for three-well L^p elastic energies in shape-memory alloys.

## Our Verified Contribution

1. **Universal Two-Sided Singular-Perturbation Scaling Sandwich (`0 < c*eps^k <= C*eps^k` and strict decay `C*eps^(k+1)*D^k < C*eps^k*D^(k+1)`) & Zero-Axiom `[]` Kernel (Lean 4 `2/2`, `1` axiom-free `[]`, `0 Classical.choice`):** certifies exact two-sided power-law scaling order.
2. **Exact-Q `k = 1..3, eps = 1/2, 1/4, 1/8` Scaling-Sandwich Audit (Python `0/0/0`):** checks strict monotone decay.
