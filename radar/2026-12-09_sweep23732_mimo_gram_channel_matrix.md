# Sweep #23732 — Mutual Information and Outage Analysis of Correlated Non-Gaussian MIMO Channels (`arXiv:2612.10334`, Cycle #2611)

- **Date:** 2026-12-09
- **Paper:** *Mutual Information and Outage Analysis of Correlated Non-Gaussian MIMO Channels*, `arXiv:2612.10334` (`Information Theory & Random Matrix Theory (cs.IT, math.ST)`)
- **Contribution:** [#21501 — `contributions/2026-12-09_mimo_gram_channel_matrix/NOTE.md`](../contributions/2026-12-09_mimo_gram_channel_matrix/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-23637` | **Verifier SHA-256:** `6df7495b94a2a1327baceecc19a51143bbd82542dc910371d23c18541f8ddc13`
- **Verification:** **CLEAN PASS** — `python -W error verify_mimo_gram_channel_matrix.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MimoGramChannelMatrix.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Gram channel identity, Weinstein-Aronszajn/Sylvester determinant duality, and PSD trace lower bound checks
- Formalized 20 Init-only Lean 4.36.0 theorems including det_eye_add_2x2, gram2x2_det_nonneg, and sylvester_1x2_det (ALL_ZERO_BAD)
