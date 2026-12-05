# On Gross-Llewellyn Smith sum rule with analytic coupling: Constructive Lean 4 Universal Sum-Rule Deviation Split proving free-valence-quark GLS value `gVal` (`= 3 * scale`) strictly bounds infrared analytic-QCD measurement `1 <= gApt` reduced by radiative gluon correction `gRad` (`gApt + gRad = gVal`), yielding `gApt < gVal` and `gVal - gApt = gRad`.

- **Original Paper:** I.A. Zemlyakov, I.R. Gabdrakhmanov, N.A. Gramotkov et al., [arXiv:2611.36698](https://arxiv.org/abs/2611.36698)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`eb7852c7cc23b3e5`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gls_sum_apt.py`](src/verify_gls_sum_apt.py), [`lean/GlsSumApt.lean`](lean/GlsSumApt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

I.A. Zemlyakov, I.R. Gabdrakhmanov, N.A. Gramotkov et al. ([arXiv:2611.36698](https://arxiv.org/abs/2611.36698), *On Gross-Llewellyn Smith sum rule with analytic coupling*) study On Gross-Llewellyn Smith sum rule with analytic coupling.

## Our Verified Contribution

1. **Universal Sum-Rule Deviation Split proving free-valence-quark GLS value `gVal` (`= 3 * scale`) strictly bounds infrared analytic-QCD measurement `1 <= gApt` reduced by radiative gluon correction `gRad` (`gApt + gRad = gVal`), yielding `gApt < gVal` and `gVal - gApt = gRad`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Gross-Llewellyn Smith Sum Rule Parton-Model vs Analytic-QCD Deviation Split) (Python `0/0/0`, `eb7852c7cc23b3e5`):** exact-Q/integer verification.
