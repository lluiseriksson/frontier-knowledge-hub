# Fluctuating Thin-Film Rupture Times via Stochastic Stuart--Landau: Constructive Lean 4 Universal Supercritical Stuart--Landau Amplitude Drift Trichotomy (Growth / Equilibrium / Saturation) & Zero-Axiom [] Kernel

- **Original Paper:** Toby Kay, Serafim Kalliadasis, [arXiv:2612.02122](https://arxiv.org/abs/2612.02122)
- **Date (UTC):** 2026-12-03T14:18:32Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`824712f26b46f48f`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_thin_film_stuart_landau.py`](src/verify_thin_film_stuart_landau.py), [`lean/ThinFilmStuartLandau.lean`](lean/ThinFilmStuartLandau.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Toby Kay and Serafim Kalliadasis ([arXiv:2612.02122](https://arxiv.org/abs/2612.02122), *Rupture Times of Fluctuating Thin Liquid Films: A Stochastic Stuart-Landau Approach*) derive closed-form mean thin-film rupture times from a weakly nonlinear stochastic Stuart--Landau amplitude reduction.

## Our Verified Contribution

1. **Universal Supercritical Stuart--Landau Amplitude Drift Trichotomy (`A > 0`: `g*A^2 < mu -> drift > 0`, `g*A^2 = mu -> drift = 0`, `mu < g*A^2 -> drift < 0`) & Zero-Axiom `[]` `(mu = 9, g = 4, A* = 3/2)` Kernel (Lean 4 `2/2`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact instability growth, equilibrium, and cubic saturation.
2. **Exact-Q Supercritical Stuart--Landau 3-Regime Audit (Python `0/0/0`):** certifies exact sign trichotomy.
