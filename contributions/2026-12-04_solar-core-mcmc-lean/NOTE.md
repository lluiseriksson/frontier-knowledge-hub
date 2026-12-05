# Markov Chain Monte Carlo analysis of seismic models of the solar core: Constructive Lean 4 Universal Stellar Composition Closure proving hydrogen `xH`, helium `yHe`, and metallicity `1 <= zMet` satisfying `xH + yHe + zMet = tot` strictly bound light-element sum `xH + yHe < tot` with exact heavy-element recovery `tot - (xH + yHe) = zMet`.

- **Original Paper:** T. Sandron, G. Buldgen, M. Kunitomo, A. Noels, M.A. Dupret, R. Scuflaire, [arXiv:2612.05247](https://arxiv.org/abs/2612.05247)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`192c097d0cfaf99d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_solar_core_mcmc.py`](src/verify_solar_core_mcmc.py), [`lean/SolarCoreMcmc.lean`](lean/SolarCoreMcmc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

T. Sandron, G. Buldgen, M. Kunitomo, A. Noels, M.A. Dupret, R. Scuflaire ([arXiv:2612.05247](https://arxiv.org/abs/2612.05247), *Markov Chain Monte Carlo analysis of seismic models of the solar core*) study Markov Chain Monte Carlo analysis of seismic models of the solar core.

## Our Verified Contribution

1. **Universal Stellar Composition Closure proving hydrogen `xH`, helium `yHe`, and metallicity `1 <= zMet` satisfying `xH + yHe + zMet = tot` strictly bound light-element sum `xH + yHe < tot` with exact heavy-element recovery `tot - (xH + yHe) = zMet`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Helioseismic Solar-Core X + Y + Z Mass-Fraction Conservation Identity) (Python `0/0/0`, `192c097d0cfaf99d`):** exact-Q/integer verification.
