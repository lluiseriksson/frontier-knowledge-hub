# Sweep #19792 — When Positivity Matters III: Two Quartics and Two Sextics (`arXiv:2612.11539`, Cycle #1785)

- **Date:** 2026-12-08
- **Paper:** *When Positivity Matters III: Two Quartics and Two Sextics*, `arXiv:2612.11539` (`Metric Geometry & Potential Theory (math.MG, math.FA)`)
- **Contribution:** [#18296 — `contributions/2026-12-08_positivity_matters_quartics_sextics/NOTE.md`](../contributions/2026-12-08_positivity_matters_quartics_sextics/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19822` | **Verifier SHA-256:** `d56184ce23ac0b5c52e14772299ff0891c53bd68364ac52ff918e81087ee5cfa`
- **Verification:** **CLEAN PASS** — `python -W error verify_positivity_matters_quartics_sextics.py` -> `CHECKS=19`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PositivityMattersQuarticsSextics.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact rational Euclidean distance-energy CND I(tau) < 0, potential expansion I(nu+tau), strict concavity I(bar nu) > avg, and rendezvous constant enclosure on 3-4-5 rectangles
- Formalized 20 Init-only Lean 4.36.0 theorems for Fermat-quartic-circle ordering, quadratic expansion orthogonality bounds, and rendezvous interval containment (ALL_ZERO_BAD)
