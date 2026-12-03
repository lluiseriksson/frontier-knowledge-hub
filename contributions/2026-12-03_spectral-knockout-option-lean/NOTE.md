# Geometry-Adapted Spectral Pricing of Two-Asset Knockout Options: Constructive Lean 4 Universal List-Induction Knockout-vs-Vanilla Price Dominance (0 <= V_ko <= V_van) & Zero-Axiom [] Kernel

- **Original Paper:** Alvin Yadav, Soren Petrat, [arXiv:2612.03885](https://arxiv.org/abs/2612.03885)
- **Date (UTC):** 2026-12-03T14:18:30Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ced9996ef9e1339c`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_spectral_knockout_option.py`](src/verify_spectral_knockout_option.py), [`lean/SpectralKnockoutOption.lean`](lean/SpectralKnockoutOption.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Alvin Yadav and Soren Petrat ([arXiv:2612.03885](https://arxiv.org/abs/2612.03885), *Geometry-Adapted Spectral Pricing of Two-Asset Knockout Options*) price two-asset European barrier options via Fourier, Bessel, and Mathieu eigenfunction expansions matching curved barriers to 0.002%.

## Our Verified Contribution

1. **Universal List-Induction Knockout-vs-Vanilla No-Arbitrage Dominance (`0 <= koVal sc <= vanVal sc` for arbitrary nonnegative weights, payoffs, and `[0,1]` survival indicators) & Zero-Axiom `[]` Kernel (Lean 4 `2/2`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively universal barrier-option dominance.
2. **Exact-Q 4-Scenario Two-Asset Knockout Dominance (`17/4 <= 25/4`) Audit (Python `0/0/0`):** certifies exact arbitrage bounds.
