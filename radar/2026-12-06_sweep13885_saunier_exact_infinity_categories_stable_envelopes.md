# Sweep #13885 — Saunier (arXiv:2502.03408): Exact Infinity-Categories & Stable Envelopes (`arXiv:2502.03408`, Cycle #1218)

- **Date:** 2026-12-06
- **Paper:** *On exact categories and their stable envelopes*, `arXiv:2502.03408` (`math.KT`)
- **Contribution:** [#12972 — `contributions/2026-12-06_saunier_exact_infinity_categories_stable_envelopes/NOTE.md`](../contributions/2026-12-06_saunier_exact_infinity_categories_stable_envelopes/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-13915` | **Lemma ID:** `LEM-2026-12-06-333316577`
- **Verification:** **CLEAN PASS** — verify_saunier_exact_infinity_categories_stable_envelopes.py PASS 11/11 + SaunierExactStableEnvelopes.lean 20 theorems BAD_AXIOMS=0 on OVH Limburgo (SHA-256 `c30abb2bc15de5246cdbbb683437d6eb5a68c818c0a40376de64b93c013b3e4c`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Checked 2x2 integer idempotent projectors P^2=P (including trace-1 oblique projectors) and complementary orthogonal splitting P(I-P) = 0.
Verified Gillet-Waldhausen chain-complex Euler additivity, suspension sign-flip chi(Sigma A) = -chi(A), and effaceable mapping-cone chi = 0.
Formalized 20 constructive zero-axiom Lean 4.36.0 theorems proving chi3 exact additivity, effaceable cone zero, complementary projector trace sum = 2, and concrete 2x2 matrix idempotence.
