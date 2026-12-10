# The Largest Common Induced Subhypergraph of Two Random Hypergraphs with Possibly Different Parameters (`arXiv:2612.08970`)

- **Cycle:** `#3132` | **Contrib:** `#25022` | **Sweep:** `#27813`
- **Opportunity ID:** `OPP-2026-12-10-27718`
- **Domain:** `Probability / Combinatorics (math.PR; math.CO)`
- **Python Verifier (`-W error`):** [`verify_random_hypergraph_match.py`](./verify_random_hypergraph_match.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=f126d2e03b6c99b0cfaa349d0c87174b0ce310bdd7524967ce383dcf04d9cce7`
- **Lean 4.36.0 Module:** [`RandomHypergraphMatch.lean`](./RandomHypergraphMatch.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies m-matching enumeration |M_m| = binom(n1,m)*binom(n2,m)*m! eq:Mmsize, Bernoulli hyperedge agreement probability pq+(1-p)(1-q) frei, and matching step recurrence.

- Verified 3 exact combinatorics & probability suites confirming exhaustive m=3 matching count 96, centered agreement bias 1/2 + 2(p-1/2)(q-1/2), and Pascal hyperedge recurrence
- Formalized 20 Init-only Lean 4.36.0 theorems including matching_agreement_centered, same_side_bias_above_half, and bijection_factorial_pos (ALL_ZERO_BAD)
