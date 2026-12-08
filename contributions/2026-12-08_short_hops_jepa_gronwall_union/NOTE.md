# Short Hops, Long Plans: Training-Free Long-Horizon Planning with JEPA World Models (`arXiv:2612.11606`)

- **Cycle:** `#2072` | **Contrib:** `#18738` | **Sweep:** `#20524`
- **Opportunity ID:** `OPP-2026-12-08-20554`
- **Domain:** `JEPA World-Model Planning & Stability Bounds (cs.RO, cs.AI, cs.LG)`
- **Python Verifier (`-W error`):** [`verify_short_hops_jepa_gronwall_union.py`](./verify_short_hops_jepa_gronwall_union.py) — `CHECKS=44`, `OVERALL: ALL PASS`, `CERT_SHA256=57b6200493f5fc50aaddba007ea96029a434ffd282376e3c3b60dab7dadd6543`
- **Lean 4.36.0 Module:** [`lean/ShortHopsJepaGronwallUnion.lean`](./lean/ShortHopsJepaGronwallUnion.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies closed-loop N-hop Bernoulli bound (1-delta)^N >= 1-N*delta, discrete Gronwall trajectory recursion e_{k+1}=L e_k+w, and quadratic goal costs.

- Verified 44 exact-Q Bernoulli union bounds across hops N in {1,2,4,8} and closed-form discrete Gronwall recurrences
- Formalized 20 Init-only Lean 4.36.0 theorems including bernoulli_two_hops, gronStep_two_steps_unit, and costSq2_symm (ALL_ZERO_BAD)
