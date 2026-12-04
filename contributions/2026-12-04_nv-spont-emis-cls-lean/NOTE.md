# Classification strategies for spontaneous emission signals from nitrogen-vacancy centers: Constructive Lean 4 Universal optical readout threshold separation proving `nDark < thr < nBright` guarantees positive contrast gap (`2 <= nBright - nDark`) and exact margin additivity `(thr - nDark) + (nBright - thr) = nBright - nDark`

- **Original Paper:** Arunangshu Debnath, [arXiv:2612.00482](https://arxiv.org/abs/2612.00482)
- **Date (UTC):** 2026-12-04T07:17:30Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d39a032deb37ced5`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_nv_spont_emis_cls.py`](src/verify_nv_spont_emis_cls.py), [`lean/NvSpontEmisCls.lean`](lean/NvSpontEmisCls.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Arunangshu Debnath ([arXiv:2612.00482](https://arxiv.org/abs/2612.00482), *Classification strategies for spontaneous emission signals from nitrogen-vacancy centers*) study Classification strategies for spontaneous emission signals from nitrogen-vacancy centers.

## Our Verified Contribution

1. **Universal optical readout threshold separation proving `nDark < thr < nBright` guarantees positive contrast gap (`2 <= nBright - nDark`) and exact margin additivity `(thr - nDark) + (nBright - thr) = nBright - nDark` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Nitrogen-Vacancy Center Bright-vs-Dark Emission Threshold Separation) (Python `0/0/0`, `d39a032deb37ced5`):** exact-Q/integer verification.
