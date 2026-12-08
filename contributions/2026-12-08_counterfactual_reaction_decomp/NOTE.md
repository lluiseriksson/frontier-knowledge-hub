# Realistic but Not Reactive? Decomposing How Learned World Models Predict the Effects of an Agent's Actions on Other Actors (`arXiv:2612.11367`)

- **Cycle:** `#2167` | **Contrib:** `#18833` | **Sweep:** `#20619`
- **Opportunity ID:** `OPP-2026-12-08-20649`
- **Domain:** `Counterfactual World Models & Multi-Actor Mediation (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_counterfactual_reaction_decomp.py`](./verify_counterfactual_reaction_decomp.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=79f3c85f57ed9dc93698a5bddbb9c380ae5abdf6c703100c6ab930f90b236c55`
- **Lean 4.36.0 Module:** [`lean/CounterfactualReactionDecomp.lean`](./lean/CounterfactualReactionDecomp.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies counterfactual mediation cancellation R = T - D = F_b(a) - Z_b(a) independent of null baseline N_b and Kendall tau^2 <= 1.

- Verified 3 exact-Q counterfactual mediation splits and rank concordance ratios inside [0, 1]
- Formalized 20 Init-only Lean 4.36.0 theorems including reactEff_independent_null, decomp_sum, and tauNum_sq_le_sum_sq (ALL_ZERO_BAD)
