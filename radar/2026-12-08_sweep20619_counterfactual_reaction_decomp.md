# Sweep #20619 — Realistic but Not Reactive? Decomposing How Learned World Models Predict the Effects of an Agent's Actions on Other Actors (`arXiv:2612.11367`, Cycle #2167)

- **Date:** 2026-12-08
- **Paper:** *Realistic but Not Reactive? Decomposing How Learned World Models Predict the Effects of an Agent's Actions on Other Actors*, `arXiv:2612.11367` (`Counterfactual World Models & Multi-Actor Mediation (cs.LG)`)
- **Contribution:** [#18833 — `contributions/2026-12-08_counterfactual_reaction_decomp/NOTE.md`](../contributions/2026-12-08_counterfactual_reaction_decomp/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20649` | **Verifier SHA-256:** `79f3c85f57ed9dc93698a5bddbb9c380ae5abdf6c703100c6ab930f90b236c55`
- **Verification:** **CLEAN PASS** — `python -W error verify_counterfactual_reaction_decomp.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CounterfactualReactionDecomp.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q counterfactual mediation splits and rank concordance ratios inside [0, 1]
- Formalized 20 Init-only Lean 4.36.0 theorems including reactEff_independent_null, decomp_sum, and tauNum_sq_le_sum_sq (ALL_ZERO_BAD)
