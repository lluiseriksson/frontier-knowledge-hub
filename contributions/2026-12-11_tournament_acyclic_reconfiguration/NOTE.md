# Reconfiguration of acyclic sets in tournaments (`arXiv:2612.17245`)

- **Cycle:** `#3530` | **Contrib:** `#27645` | **Sweep:** `#30881`
- **Opportunity ID:** `OPP-2026-12-11-30341`
- **Domain:** `Combinatorics (math.CO)`
- **Python Verifier (`-W error`):** [`verify_tournament_acyclic_reconfiguration.py`](./verify_tournament_acyclic_reconfiguration.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=3f1350c7a015d9bf5d2acb625f87d577efab0759777ac8a463f01f959178ac73`
- **Lean 4.36.0 Module:** [`TournamentAcyclicReconfiguration.lean`](./TournamentAcyclicReconfiguration.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies tournament acyclic-set reconfiguration combinatorics: C_5^(1,2) regular tournament acyclic-3 enumeration (5 triples, 0 quads) & n(n-1)/2 arc count, E1/E2/E3 vertex-doubling TAR gadget conservation (C(8,2) = 28 arcs), and transitive tripartition 3*max(|X+Y|, |Y+Z|, |Z+X|) >= 2*n.

- Verified 3 exact-Q tournament-reconfiguration suites confirming 3-cycle characterization, PSPACE gadget doubling, and T_5'/U_5-free tripartition bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including acyclic_plus_fvs_equals_vertices, tripartition_pair_lower_bound, and odd_tournament_twop_plus_one (ALL_ZERO_BAD)
