# The class of tripods is a boundary class for upper domination and upper irredundance (`arXiv:2612.09553`)

- **Cycle:** `#2905` | **Contrib:** `#23670` | **Sweep:** `#26251`
- **Opportunity ID:** `OPP-2026-12-10-26156`
- **Domain:** `Combinatorics & Graph Theory (math.CO)`
- **Python Verifier (`-W error`):** [`verify_tripod_irredundance.py`](./verify_tripod_irredundance.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=f7d80335251a8eae873c046f4fecd89b74a312a587321972d72ad854a3345b83`
- **Lean 4.36.0 Module:** [`TripodUpperIrredundance.lean`](./TripodUpperIrredundance.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact alpha(G) <= Gamma(G) <= IR(G), irredundance heredity prop:basic, exact 4j-subdivision equality Gamma(H^{(4j)}) = IR(H^{(4j)}) = IR(H) + 2*j*m, and parity bounds eq:kbounds.

- Verified 3 exact subset-enumeration graph suites across K3, P4, C4, C5, tripod T_{1,2,2}, and 11-vertex 4-subdivision P_3^{(4)}
- Formalized 20 Init-only Lean 4.36.0 theorems including dom_irred_chain, subdiv_4j_formula_step, and parity_bound_even (ALL_ZERO_BAD)
