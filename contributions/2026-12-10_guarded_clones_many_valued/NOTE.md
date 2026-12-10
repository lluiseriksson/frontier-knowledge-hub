# Finite Bases and Direct-Control Circuits for Guarded Clones of Many-Valued Operations (`arXiv:2612.09573`)

- **Cycle:** `#2897` | **Contrib:** `#23662` | **Sweep:** `#26243`
- **Opportunity ID:** `OPP-2026-12-10-26148`
- **Domain:** `Universal Algebra & Many-Valued Logic (math.LO)`
- **Python Verifier (`-W error`):** [`verify_guarded_clones.py`](./verify_guarded_clones.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=e8ac35c572ba9cfce73e7cfcc371bb030d2891205ed9d70438f61f8f2f76ca22`
- **Lean 4.36.0 Module:** [`GuardedClonesManyValued.lean`](./GuardedClonesManyValued.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies guarded clone truth-table inclusion-exclusion count prop:tablecount against exhaustive enumeration (k=2,3), exclusion of majority and choice functions prop:FS-exclude, and direct-control cone bounds.

- Verified 3 exact combinatorial suites covering brute-force vs formula match on |F_S cap P_k(n)|, non-existence of guarded majority on k=2,3, and binary guard lifts
- Formalized 20 Init-only Lean 4.36.0 theorems including majority_excludes_guarded_bool, choice_fn_excludes_guard_sel, and control_cone_fanin_bound (ALL_ZERO_BAD)
