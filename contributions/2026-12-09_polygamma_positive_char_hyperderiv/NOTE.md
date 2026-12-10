# On polygamma functions in positive characteristic (`arXiv:2612.09875`)

- **Cycle:** `#2799` | **Contrib:** `#23189` | **Sweep:** `#25700`
- **Opportunity ID:** `OPP-2026-12-09-25605`
- **Domain:** `Function Field Arithmetic & Positive Characteristic, Polygamma Functions (math.NT)`
- **Python Verifier (`-W error`):** [`verify_polygamma_hasse.py`](./verify_polygamma_hasse.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=97e3dfe2b76a6730eb5ea6c60984663717379036aae78616b77d7741b9d04780`
- **Lean 4.36.0 Module:** [`lean/PolygammaHyperderivative.lean`](./lean/PolygammaHyperderivative.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Hasse-Schmidt Taylor shift (763261/1200000) & higher Leibniz rules through order 5, F_p Frobenius vanishing (p=3,5,7), and Pellarin product (249128/383643).

- Verified 3 exact-Q suites covering Hasse-Schmidt Taylor/Leibniz identities up to order 5, characteristic p=3,5,7 Lucas vanishing, and truncated Pellarin L-product
- Formalized 20 Init-only Lean 4.36.0 theorems including hasse2_vandermonde_leibniz, taylorShift2_hasse_expansion, and leibniz3Term_symm (ALL_ZERO_BAD)
