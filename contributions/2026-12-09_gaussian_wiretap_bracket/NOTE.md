# When Does a Zero Symbol Improve Secrecy? Optimal Signaling for Peak-Constrained Gaussian Wiretap Channels (`arXiv:2612.10847`)

- **Cycle:** `#2393` | **Contrib:** `#20519` | **Sweep:** `#22625`
- **Opportunity ID:** `OPP-2026-12-09-22215`
- **Domain:** `Peak-Constrained Gaussian Wiretap Secrecy & KKT Concavity (cs.IT)`
- **Python Verifier (`-W error`):** [`verify_gaussian_wiretap_bracket.py`](./verify_gaussian_wiretap_bracket.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=08b44a19cceb8c1998da31ef3475ff6e63f7b7c24bead007b7347de373e995fe`
- **Lean 4.36.0 Module:** [`lean/GaussianWiretapBracket.lean`](./lean/GaussianWiretapBracket.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Gaussian wiretap secrecy bracket F(U_R) <= C_s(R) <= upper bound, KKT KL-difference directional step, and degraded channel monotonicity.

- Verified 3 exact-Q degraded Gaussian/BSC wiretap secrecy gap, KL concavity envelope, and peak-radius tail scaling checks
- Formalized 20 Init-only Lean 4.36.0 theorems including bracketGap_triangle, kktStep_concavity_degrade, and capacityMargin_le_bracketGap (ALL_ZERO_BAD)
