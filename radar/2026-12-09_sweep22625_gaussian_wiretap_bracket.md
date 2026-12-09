# Sweep #22625 — When Does a Zero Symbol Improve Secrecy? Optimal Signaling for Peak-Constrained Gaussian Wiretap Channels (`arXiv:2612.10847`, Cycle #2393)

- **Date:** 2026-12-09
- **Paper:** *When Does a Zero Symbol Improve Secrecy? Optimal Signaling for Peak-Constrained Gaussian Wiretap Channels*, `arXiv:2612.10847` (`Peak-Constrained Gaussian Wiretap Secrecy & KKT Concavity (cs.IT)`)
- **Contribution:** [#20519 — `contributions/2026-12-09_gaussian_wiretap_bracket/NOTE.md`](../contributions/2026-12-09_gaussian_wiretap_bracket/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22215` | **Verifier SHA-256:** `08b44a19cceb8c1998da31ef3475ff6e63f7b7c24bead007b7347de373e995fe`
- **Verification:** **CLEAN PASS** — `python -W error verify_gaussian_wiretap_bracket.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true GaussianWiretapBracket.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q degraded Gaussian/BSC wiretap secrecy gap, KL concavity envelope, and peak-radius tail scaling checks
- Formalized 20 Init-only Lean 4.36.0 theorems including bracketGap_triangle, kktStep_concavity_degrade, and capacityMargin_le_bracketGap (ALL_ZERO_BAD)
