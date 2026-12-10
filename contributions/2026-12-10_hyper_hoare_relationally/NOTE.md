# Hyper Hoare Logic, Relationally (Extended version) (`arXiv:2612.08364`)

- **Cycle:** `#3336` | **Contrib:** `#25921` | **Sweep:** `#28907`
- **Opportunity ID:** `OPP-2026-12-10-28812`
- **Domain:** `Programming Languages / Logic in CS (cs.PL; cs.LO)`
- **Python Verifier (`-W error`):** [`verify_hyper_hoare_relationally.py`](./verify_hyper_hoare_relationally.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=bf9d5874492bf0c3c3bd92869720d9433762b1292bba285cc26ec6d795795c88`
- **Lean 4.36.0 Module:** [`HyperHoareRelationally.lean`](./HyperHoareRelationally.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies relational trace-length invariant |tr0| + |tr1| = min(n, N0 + N1) (eq:inv-lengths), exact loop-free weakest precondition across 49 states (thm:loop-free-wp), and witness refutation P' |= P => {P'} C {not Q} (thm:general-disproving).

- Verified 3 exact program-logic suites confirming bounded trace allocation invariants, loop-free weakest preconditions over 49 state pairs, and refutation witnesses
- Formalized 20 Init-only Lean 4.36.0 theorems including loop_free_wp_shift, weakest_pre_reverse, and trace_length_sum_cap (ALL_ZERO_BAD)
