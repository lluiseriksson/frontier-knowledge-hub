# From Fluxes to Traits: Uncertainty-aware one-point estimation of ecosystem-scale maximum carboxylation rate: Constructive Lean 4 Universal Trait Confidence-Interval Split proving an uncertainty-aware one-point Vcmax estimate `lo <= vEst <= hi` decomposes total interval width into exact lower and upper half-widths `(vEst - lo) + (hi - vEst) = hi - lo`.

- **Original Paper:** Jisu Han, Weiwei Zhan, Jiangong Liu, Youngryel Ryu, Francesco Giardina, Pierre Gentine, [arXiv:2612.05137](https://arxiv.org/abs/2612.05137)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4d013b0597027d91`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_onept_vcmax_flux.py`](src/verify_onept_vcmax_flux.py), [`lean/OneptVcmaxFlux.lean`](lean/OneptVcmaxFlux.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jisu Han, Weiwei Zhan, Jiangong Liu, Youngryel Ryu, Francesco Giardina, Pierre Gentine ([arXiv:2612.05137](https://arxiv.org/abs/2612.05137), *From Fluxes to Traits: Uncertainty-aware one-point estimation of ecosystem-scale maximum carboxylation rate*) study From Fluxes to Traits: Uncertainty-aware one-point estimation of ecosystem-scale maximum carboxylation rate.

## Our Verified Contribution

1. **Universal Trait Confidence-Interval Split proving an uncertainty-aware one-point Vcmax estimate `lo <= vEst <= hi` decomposes total interval width into exact lower and upper half-widths `(vEst - lo) + (hi - vEst) = hi - lo`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (One-Point Ecosystem Maximum Carboxylation Rate Uncertainty Bracket) (Python `0/0/0`, `4d013b0597027d91`):** exact-Q/integer verification.
