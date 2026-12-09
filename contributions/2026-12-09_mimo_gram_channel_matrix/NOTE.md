# Mutual Information and Outage Analysis of Correlated Non-Gaussian MIMO Channels (`arXiv:2612.10334`)

- **Cycle:** `#2611` | **Contrib:** `#21501` | **Sweep:** `#23732`
- **Opportunity ID:** `OPP-2026-12-09-23637`
- **Domain:** `Information Theory & Random Matrix Theory (cs.IT, math.ST)`
- **Python Verifier (`-W error`):** [`verify_mimo_gram_channel_matrix.py`](./verify_mimo_gram_channel_matrix.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=6df7495b94a2a1327baceecc19a51143bbd82542dc910371d23c18541f8ddc13`
- **Lean 4.36.0 Module:** [`lean/MimoGramChannelMatrix.lean`](./lean/MimoGramChannelMatrix.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies MIMO Gram mutual-information matrix equality H_n H_n^T = S_n, 2x3 Sylvester identity det(I_2 + rho A A^T) = det(I_3 + rho A^T A), and PSD det>=1+rho*tr.

- Verified 3 exact-Q Gram channel identity, Weinstein-Aronszajn/Sylvester determinant duality, and PSD trace lower bound checks
- Formalized 20 Init-only Lean 4.36.0 theorems including det_eye_add_2x2, gram2x2_det_nonneg, and sylvester_1x2_det (ALL_ZERO_BAD)
