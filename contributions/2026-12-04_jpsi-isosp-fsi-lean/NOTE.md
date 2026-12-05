# Isospin violation and final-state interactions in $J/ψ,\ ψ(3686)\toΛ\barΛπ^0η$: Constructive Lean 4 Universal Isospin-Mixing Partial-Wave Budget proving `a_0(980)-f_0(980)` charmonium decay signal `wTot` separated into tree-level scalar transition `wTr` and meson-baryon triangle FSI rescattering `1 <= wFsi` (`wTr + wFsi = wTot`) satisfies `wTr < wTot` and `wTot - wTr = wFsi`.

- **Original Paper:** Jing Song, Yu-Shan Ren, Eulogio Oset, [arXiv:2611.36336](https://arxiv.org/abs/2611.36336)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c079fb4f717ed153`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_jpsi_isosp_fsi.py`](src/verify_jpsi_isosp_fsi.py), [`lean/JpsiIsospFsi.lean`](lean/JpsiIsospFsi.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jing Song, Yu-Shan Ren, Eulogio Oset ([arXiv:2611.36336](https://arxiv.org/abs/2611.36336), *Isospin violation and final-state interactions in $J/ψ,\ ψ(3686)\toΛ\barΛπ^0η$*) study Isospin violation and final-state interactions in $J/ψ,\ ψ(3686)\toΛ\barΛπ^0η$.

## Our Verified Contribution

1. **Universal Isospin-Mixing Partial-Wave Budget proving `a_0(980)-f_0(980)` charmonium decay signal `wTot` separated into tree-level scalar transition `wTr` and meson-baryon triangle FSI rescattering `1 <= wFsi` (`wTr + wFsi = wTot`) satisfies `wTr < wTot` and `wTot - wTr = wFsi`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Charmonium Isospin-Violating Decay Direct-vs-Rescattering-FSI Amplitude Split) (Python `0/0/0`, `c079fb4f717ed153`):** exact-Q/integer verification.
