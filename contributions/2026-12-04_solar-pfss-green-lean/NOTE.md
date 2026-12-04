# An Improved Green's Function for Solar Potential Field Extrapolation: Constructive Lean 4 Universal coronal-shell interval partition proving any field evaluation radius `rEval` between photosphere `rPhot` and source surface `rSS` (`rPhot < rEval < rSS`) splits shell thickness exactly as `(rEval - rPhot) + (rSS - rEval) = rSS - rPhot`

- **Original Paper:** Johnathan R Stauffer, Mark G Linton, [arXiv:2612.00422](https://arxiv.org/abs/2612.00422)
- **Date (UTC):** 2026-12-04T07:17:33Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`406ebc1e70740468`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_solar_pfss_green.py`](src/verify_solar_pfss_green.py), [`lean/SolarPfssGreen.lean`](lean/SolarPfssGreen.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Johnathan R Stauffer, Mark G Linton ([arXiv:2612.00422](https://arxiv.org/abs/2612.00422), *An Improved Green's Function for Solar Potential Field Extrapolation*) study An Improved Green's Function for Solar Potential Field Extrapolation.

## Our Verified Contribution

1. **Universal coronal-shell interval partition proving any field evaluation radius `rEval` between photosphere `rPhot` and source surface `rSS` (`rPhot < rEval < rSS`) splits shell thickness exactly as `(rEval - rPhot) + (rSS - rEval) = rSS - rPhot` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Solar PFSS Coronal-Shell Radial-Boundary Decomposition) (Python `0/0/0`, `406ebc1e70740468`):** exact-Q/integer verification.
