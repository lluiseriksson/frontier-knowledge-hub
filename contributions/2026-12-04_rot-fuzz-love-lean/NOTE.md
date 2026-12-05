# Rotating fuzzballs make Love real ... and more: Constructive Lean 4 Universal Tidal-Response Split proving rotating-fuzzball tidal susceptibility `tTot` decomposed into non-zero real conservative Love number `tCons` and dissipative absorption component `1 <= tDiss` (`tCons + tDiss = tTot`) satisfies `tCons < tTot` and `tTot - tCons = tDiss`.

- **Original Paper:** Massimo Bianchi, Angèle Lochet, Daniel Panella, [arXiv:2611.39975](https://arxiv.org/abs/2611.39975)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d1d2ec46dedecb5c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rot_fuzz_love.py`](src/verify_rot_fuzz_love.py), [`lean/RotFuzzLove.lean`](lean/RotFuzzLove.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Massimo Bianchi, Angèle Lochet, Daniel Panella ([arXiv:2611.39975](https://arxiv.org/abs/2611.39975), *Rotating fuzzballs make Love real ... and more*) study Rotating fuzzballs make Love real ... and more.

## Our Verified Contribution

1. **Universal Tidal-Response Split proving rotating-fuzzball tidal susceptibility `tTot` decomposed into non-zero real conservative Love number `tCons` and dissipative absorption component `1 <= tDiss` (`tCons + tDiss = tTot`) satisfies `tCons < tTot` and `tTot - tCons = tDiss`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Rotating-Fuzzball Tidal Response Conservative-Love vs Dissipative Partition) (Python `0/0/0`, `d1d2ec46dedecb5c`):** exact-Q/integer verification.
