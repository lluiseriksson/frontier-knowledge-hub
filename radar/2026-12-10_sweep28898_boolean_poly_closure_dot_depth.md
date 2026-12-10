# Sweep #28898 — A generic characterization of Boolean polynomial closure and application to the dot-depth hierarchy (`arXiv:2612.08408`, Cycle #3327)

- **Date:** 2026-12-10
- **Paper:** *A generic characterization of Boolean polynomial closure and application to the dot-depth hierarchy*, `arXiv:2612.08408` (`Formal Languages and Automata Theory (cs.FL)`)
- **Contribution:** [#25912 — `contributions/2026-12-10_boolean_poly_closure_dot_depth/NOTE.md`](../contributions/2026-12-10_boolean_poly_closure_dot_depth/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28803` | **Verifier SHA-256:** `654f3296eba5076254476e6aa676373333e256e524e724276c004e12711b4e15`
- **Verification:** **CLEAN PASS** — `python -W error verify_boolean_poly_closure_dot_depth.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true BooleanPolyClosureDotDepth.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact finite-monoid suites confirming BPol equations across all 27 triples and 729 swap tuples plus Z/2Z H-group omega idempotents
- Formalized 20 Init-only Lean 4.36.0 theorems including prefix_suffix_split, green_j_order_trans, and green_h_antisymm (ALL_ZERO_BAD)
