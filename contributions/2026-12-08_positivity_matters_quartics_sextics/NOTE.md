# When Positivity Matters III: Two Quartics and Two Sextics (`arXiv:2612.11539`)

- **Cycle:** `#1785` | **Contrib:** `#18296` | **Sweep:** `#19792`
- **Opportunity ID:** `OPP-2026-12-08-19822`
- **Domain:** `Metric Geometry & Potential Theory (math.MG, math.FA)`
- **Python Verifier (`-W error`):** [`verify_positivity_matters_quartics_sextics.py`](./verify_positivity_matters_quartics_sextics.py) — `CHECKS=19`, `OVERALL: ALL PASS`, `CERT_SHA256=d56184ce23ac0b5c52e14772299ff0891c53bd68364ac52ff918e81087ee5cfa`
- **Lean 4.36.0 Module:** [`lean/PositivityMattersQuarticsSextics.lean`](./lean/PositivityMattersQuarticsSextics.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Separates M^+ < M on Fermat curves x^q+y^q=1 (q>2) from M^+ = M on near-circular quartic/sextic ovals via conditional negative definiteness I(tau) <= 0 and Bjorck potential bounds.

- Verified exact rational Euclidean distance-energy CND I(tau) < 0, potential expansion I(nu+tau), strict concavity I(bar nu) > avg, and rendezvous constant enclosure on 3-4-5 rectangles
- Formalized 20 Init-only Lean 4.36.0 theorems for Fermat-quartic-circle ordering, quadratic expansion orthogonality bounds, and rendezvous interval containment (ALL_ZERO_BAD)
