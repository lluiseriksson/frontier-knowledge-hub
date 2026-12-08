# Sweep #20013 — Towards a new topological stopping criterion for Neural Networks using Ricci Flow: The Gap Rule (`arXiv:2612.11657`, Cycle #2006)

- **Date:** 2026-12-08
- **Paper:** *Towards a new topological stopping criterion for Neural Networks using Ricci Flow: The Gap Rule*, `arXiv:2612.11657` (`Geometric Deep Learning & Discrete Curvature (cs.LG)`)
- **Contribution:** [#18517 — `contributions/2026-12-08_forman_ricci_neural_gap/NOTE.md`](../contributions/2026-12-08_forman_ricci_neural_gap/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20043` | **Verifier SHA-256:** `9834277c4145df041b939fc70a01f01e20d52d229320430b00014431462eb76b`
- **Verification:** **CLEAN PASS** — `python -W error verify_forman_ricci_neural_gap.py` -> `CHECKS=8`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true FormanRicciNeuralGap.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 8 exact combinatorial/Q Forman curvature sums across C_5, K_4, K_{2,3}, S_4, P_4 and discrete Ricci flow updates
- Formalized 20 Init-only Lean 4.36.0 theorems including formanEdgeCurv_symm, formanEdgeCurv_expander_neg, and ricciFlowStep_stretches_neg (ALL_ZERO_BAD)
