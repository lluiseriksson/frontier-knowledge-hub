# A deterministic 2-approximation via linear programming for directed feedback vertex sets in tournaments (`arXiv:2612.15472`)

- **Cycle:** `#3374` | **Contrib:** `#26309` | **Sweep:** `#29390`
- **Opportunity ID:** `OPP-2026-12-10-29295`
- **Domain:** `Data Structures and Algorithms (cs.DS); Discrete Mathematics (cs.DM)`
- **Python Verifier (`-W error`):** [`verify_tournament_dfvs_two_approx.py`](./verify_tournament_dfvs_two_approx.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=97de260a9396d4328dfe263ab82115ba5303db48eef730bc24b8ddd8f8da811d`
- **Lean 4.36.0 Module:** [`TournamentDfvsTwoApprox.lean`](./TournamentDfvsTwoApprox.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies triangle & pair transitive tournament inequalities across all {0,1}^3 subsets (eq:triple, eq:pair), exact 2-approximation rounding duality w(V - I) <= 2*(W - h(y)) on tight C_3 vertex (thm:main), and admissible anchor amplification (lem:admissible, eq:amplify).

- Verified 3 exact combinatorial-LP suites confirming triangle/pair inequalities, tight 2-approximation DFVS duality, and admissible amplification bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including dfvs_two_approximation_bound, admissible_anchor_inequality, and pair_indicator_upper (ALL_ZERO_BAD)
