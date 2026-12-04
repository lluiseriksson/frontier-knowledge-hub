# Sweep #5184 — Noetherian Enveloping Algebras in Positive Characteristic (Zassenhaus Approach) (`arXiv:2612.05244`, Cycle #373)

- **Date:** 2026-12-04
- **Paper:** *The Noetherian Property for Enveloping Algebras in Positive Characteristic*, `arXiv:2612.05244` (`math.RA / math.RT`)
- **Contribution:** [#5038 — `contributions/2026-12-04_zassenhaus_enveloping/NOTE.md`](../contributions/2026-12-04_zassenhaus_enveloping/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-5209` | **Lemma ID:** `LEM-2026-12-04-333315733`
- **Verification:** **CLEAN PASS** — python -W error verify_zassenhaus_enveloping.py (OVERALL: ALL PASS, ZERO floats; non-commutative F_p PBW Jacobson/Zassenhaus A_k checks, Ker(ad_m) nullspace, 195 monoid homs, 234 rational polylog/Mathieu checks) + Lean 4.36.0 (20/20 theorems, 0 sorry, 0 warnings, 0 Classical.choice). (SHA-256 `e0a1c85f4325e5c16fa823488b38aeddbf601a0af3e2f98a4eec39aa204b31f8`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact F_p (p=2,3,5) non-commutative PBW arithmetic on positive Witt quotient verifies Jacobson expansion (11 pairs), Zassenhaus commutator/filtration identities (65 checks), and exact central Ker(ad_m) nullspaces (8 dims, 8 explicit elements).
Exhaustive finite-monoid dichotomy (195 homomorphisms) and rational Faulhaber/Mathieu bounds (234 Fraction checks) verified alongside 20 constructive Lean 4.36.0 theorems [6,420/6,420].
