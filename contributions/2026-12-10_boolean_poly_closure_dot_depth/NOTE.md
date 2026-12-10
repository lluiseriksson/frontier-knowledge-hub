# A generic characterization of Boolean polynomial closure and application to the dot-depth hierarchy (`arXiv:2612.08408`)

- **Cycle:** `#3327` | **Contrib:** `#25912` | **Sweep:** `#28898`
- **Opportunity ID:** `OPP-2026-12-10-28803`
- **Domain:** `Formal Languages and Automata Theory (cs.FL)`
- **Python Verifier (`-W error`):** [`verify_boolean_poly_closure_dot_depth.py`](./verify_boolean_poly_closure_dot_depth.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=654f3296eba5076254476e6aa676373333e256e524e724276c004e12711b4e15`
- **Lean 4.36.0 Module:** [`BooleanPolyClosureDotDepth.lean`](./BooleanPolyClosureDotDepth.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies BPol finite-monoid equation (esete)^{omega+1} = (esete)^omega t (esete)^omega on all 27 triples of 3-element semilattice band (eq:bpolcapol), non-aperiodic Z/2Z H-group law s^omega = e (lem:htogroup), and all 729 generalized swap 6-tuples (eq:genswap).

- Verified 3 exact finite-monoid suites confirming BPol equations across all 27 triples and 729 swap tuples plus Z/2Z H-group omega idempotents
- Formalized 20 Init-only Lean 4.36.0 theorems including prefix_suffix_split, green_j_order_trans, and green_h_antisymm (ALL_ZERO_BAD)
