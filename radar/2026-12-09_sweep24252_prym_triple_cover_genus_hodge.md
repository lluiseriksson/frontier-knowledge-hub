# Sweep #24252 — Cyclic Triple Covers of Elliptic Curves and a Hermitian Modular Fourfold I: The Prym Map (`arXiv:2612.10122`, Cycle #2686)

- **Date:** 2026-12-09
- **Paper:** *Cyclic Triple Covers of Elliptic Curves and a Hermitian Modular Fourfold I: The Prym Map*, `arXiv:2612.10122` (`Algebraic Geometry & Number Theory, Prym Maps & Triple Covers (math.AG, math.NT)`)
- **Contribution:** [#21921 — `contributions/2026-12-09_prym_triple_cover_genus_hodge/NOTE.md`](../contributions/2026-12-09_prym_triple_cover_genus_hodge/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24157` | **Verifier SHA-256:** `7a295c5e18bf4b887fd1bc72b724384cd761f3810709290606e28da19ada03c6`
- **Verification:** **CLEAN PASS** — `python -W error verify_prym_triple_cover_genus_hodge.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PrymTripleCoverGenusHodge.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-integer Hodge eigenspace and genus decomposition rows ((1,1)->g=3, (1,2)->g=4, (2,2)->g=5)
- Formalized 20 Init-only Lean 4.36.0 theorems including hodge_dimension_identity_scaled, prym_dimension_formula, and hodge_difference_invariant (ALL_ZERO_BAD)
