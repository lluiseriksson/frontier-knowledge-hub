# Sweep #25700 — On polygamma functions in positive characteristic (`arXiv:2612.09875`, Cycle #2799)

- **Date:** 2026-12-09
- **Paper:** *On polygamma functions in positive characteristic*, `arXiv:2612.09875` (`Function Field Arithmetic & Positive Characteristic, Polygamma Functions (math.NT)`)
- **Contribution:** [#23189 — `contributions/2026-12-09_polygamma_positive_char_hyperderiv/NOTE.md`](../contributions/2026-12-09_polygamma_positive_char_hyperderiv/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-25605` | **Verifier SHA-256:** `97e3dfe2b76a6730eb5ea6c60984663717379036aae78616b77d7741b9d04780`
- **Verification:** **CLEAN PASS** — `python -W error verify_polygamma_hasse.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PolygammaHyperderivative.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering Hasse-Schmidt Taylor/Leibniz identities up to order 5, characteristic p=3,5,7 Lucas vanishing, and truncated Pellarin L-product
- Formalized 20 Init-only Lean 4.36.0 theorems including hasse2_vandermonde_leibniz, taylorShift2_hasse_expansion, and leibniz3Term_symm (ALL_ZERO_BAD)
