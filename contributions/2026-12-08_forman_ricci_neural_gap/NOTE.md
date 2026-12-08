# Towards a new topological stopping criterion for Neural Networks using Ricci Flow: The Gap Rule (`arXiv:2612.11657`)

- **Cycle:** `#2006` | **Contrib:** `#18517` | **Sweep:** `#20013`
- **Opportunity ID:** `OPP-2026-12-08-20043`
- **Domain:** `Geometric Deep Learning & Discrete Curvature (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_forman_ricci_neural_gap.py`](./verify_forman_ricci_neural_gap.py) — `CHECKS=8`, `OVERALL: ALL PASS`, `CERT_SHA256=9834277c4145df041b939fc70a01f01e20d52d229320430b00014431462eb76b`
- **Lean 4.36.0 Module:** [`lean/FormanRicciNeuralGap.lean`](./lean/FormanRicciNeuralGap.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies unweighted Forman-Ricci tensor sum Ric(G) = 4|E| - sum deg(v)^2, Cauchy-Schwarz upper bound 4|E| - 4|E|^2/|V|, and Ricci flow sign stretch.

- Verified 8 exact combinatorial/Q Forman curvature sums across C_5, K_4, K_{2,3}, S_4, P_4 and discrete Ricci flow updates
- Formalized 20 Init-only Lean 4.36.0 theorems including formanEdgeCurv_symm, formanEdgeCurv_expander_neg, and ricciFlowStep_stretches_neg (ALL_ZERO_BAD)
