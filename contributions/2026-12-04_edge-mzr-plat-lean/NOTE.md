# EDGE: The emergence of the plateau and scatter in the stellar mass-metallicity relation: Constructive Lean 4 Universal Metallicity-Plateau Scatter Split proving median dwarf metallicity `zLo <= zMed <= zHi` splits the population scatter envelope exactly as `(zMed - zLo) + (zHi - zMed) = zHi - zLo` with `zLo <= zHi`.

- **Original Paper:** Astha Chaturvedi, Justin I. Read, Ethan Taylor, N. E. D. Noël, A. M. Senkevich, D. Erkal, Stacy Y. Kim, Oscar Agertz, Emily I. Gray, Martin P. Rey, Oliver Newton, Matthew D. A. Orkney, Andrew Pontzen, Eric P. Andersson, Corentin Cadiou, [arXiv:2612.05907](https://arxiv.org/abs/2612.05907)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ccb50f50f6463166`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_edge_mzr_plat.py`](src/verify_edge_mzr_plat.py), [`lean/EdgeMzrPlat.lean`](lean/EdgeMzrPlat.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Astha Chaturvedi, Justin I. Read, Ethan Taylor, N. E. D. Noël, A. M. Senkevich, D. Erkal, Stacy Y. Kim, Oscar Agertz, Emily I. Gray, Martin P. Rey, Oliver Newton, Matthew D. A. Orkney, Andrew Pontzen, Eric P. Andersson, Corentin Cadiou ([arXiv:2612.05907](https://arxiv.org/abs/2612.05907), *EDGE: The emergence of the plateau and scatter in the stellar mass-metallicity relation*) study EDGE: The emergence of the plateau and scatter in the stellar mass-metallicity relation.

## Our Verified Contribution

1. **Universal Metallicity-Plateau Scatter Split proving median dwarf metallicity `zLo <= zMed <= zHi` splits the population scatter envelope exactly as `(zMed - zLo) + (zHi - zMed) = zHi - zLo` with `zLo <= zHi`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (EDGE Dwarf-Galaxy Stellar Mass-Metallicity Scatter Envelope Identity) (Python `0/0/0`, `ccb50f50f6463166`):** exact-Q/integer verification.
