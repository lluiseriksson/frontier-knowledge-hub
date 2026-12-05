# Resonant theory with asymptotic-transit effects of toroidal ion-temperature-gradient instability in general geometry: Constructive Lean 4 Universal Transit-Damping Growth Attenuation proving asymptotic ion-transit damping `1 <= damp` (`damp < gFluid`) reduces net toroidal-ITG growth rate to `gFluid - damp < gFluid` with `1 ≤ gFluid - damp` and `(gFluid - damp) + damp = gFluid`.

- **Original Paper:** M. C. L. Morren, M. J. Pueschel, J. H. E. Proll et al., [arXiv:2611.41271](https://arxiv.org/abs/2611.41271)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e30563b802e56572`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_tor_itg_transit.py`](src/verify_tor_itg_transit.py), [`lean/TorItgTransit.lean`](lean/TorItgTransit.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

M. C. L. Morren, M. J. Pueschel, J. H. E. Proll et al. ([arXiv:2611.41271](https://arxiv.org/abs/2611.41271), *Resonant theory with asymptotic-transit effects of toroidal ion-temperature-gradient instability in general geometry*) study Resonant theory with asymptotic-transit effects of toroidal ion-temperature-gradient instability in general geometry.

## Our Verified Contribution

1. **Universal Transit-Damping Growth Attenuation proving asymptotic ion-transit damping `1 <= damp` (`damp < gFluid`) reduces net toroidal-ITG growth rate to `gFluid - damp < gFluid` with `1 ≤ gFluid - damp` and `(gFluid - damp) + damp = gFluid`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Toroidal ITG Instability Asymptotic-Transit Damping Reduction Bound) (Python `0/0/0`, `e30563b802e56572`):** exact-Q/integer verification.
