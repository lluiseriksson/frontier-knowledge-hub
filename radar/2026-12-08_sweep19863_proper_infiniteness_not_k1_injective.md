# Sweep #19863 — Proper infiniteness does not imply K_1-injectivity (`arXiv:2612.11305`, Cycle #1856)

- **Date:** 2026-12-08
- **Paper:** *Proper infiniteness does not imply K_1-injectivity*, `arXiv:2612.11305` (`Operator Algebras & C*-K-Theory (math.OA)`)
- **Contribution:** [#18367 — `contributions/2026-12-08_proper_infiniteness_not_k1_injective/NOTE.md`](../contributions/2026-12-08_proper_infiniteness_not_k1_injective/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19893` | **Verifier SHA-256:** `daf6cc6a8c4135c6cc8eb396d11992b3d01c73118f7b054615e48604f0f67a57`
- **Verification:** **CLEAN PASS** — `python -W error verify_proper_infiniteness_not_k1_injective.py` -> `CHECKS=26`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ProperInfinitenessNotK1Injective.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Q orthogonal Cuntz-isometry truncations with strictly proper range trace 2n < 2n+1, SL(2,Q) unitary lifts, and BRR 8-case obstruction truth table
- Formalized 20 Init-only Lean 4.36.0 theorems for Cuntz projection deficiency, rational unitary determinant conservation, and BRR obstruction logic (ALL_ZERO_BAD)
