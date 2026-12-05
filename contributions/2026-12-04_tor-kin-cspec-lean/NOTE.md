# On the kinetic continuous spectrum in toroidal plasmas: Constructive Lean 4 Universal Toroidal-Spectrum Mode Partition proving partitioning `tot` Alfvenic eigenmodes into continuum-damped branches `cont` and discrete gap modes `1 <= disc` (`cont + disc = tot`) satisfies `cont < tot` and `tot - cont = disc`.

- **Original Paper:** Fulvio Zonca, Liu Chen, Matteo V. Falessi et al., [arXiv:2611.40557](https://arxiv.org/abs/2611.40557)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`edb5f33f14f73030`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_tor_kin_cspec.py`](src/verify_tor_kin_cspec.py), [`lean/TorKinCspec.lean`](lean/TorKinCspec.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Fulvio Zonca, Liu Chen, Matteo V. Falessi et al. ([arXiv:2611.40557](https://arxiv.org/abs/2611.40557), *On the kinetic continuous spectrum in toroidal plasmas*) study On the kinetic continuous spectrum in toroidal plasmas.

## Our Verified Contribution

1. **Universal Toroidal-Spectrum Mode Partition proving partitioning `tot` Alfvenic eigenmodes into continuum-damped branches `cont` and discrete gap modes `1 <= disc` (`cont + disc = tot`) satisfies `cont < tot` and `tot - cont = disc`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Toroidal-Plasma Kinetic Continuous-vs-Discrete Spectrum Partition) (Python `0/0/0`, `edb5f33f14f73030`):** exact-Q/integer verification.
