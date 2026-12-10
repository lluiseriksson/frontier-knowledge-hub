# Sweep #28907 — Hyper Hoare Logic, Relationally (Extended version) (`arXiv:2612.08364`, Cycle #3336)

- **Date:** 2026-12-10
- **Paper:** *Hyper Hoare Logic, Relationally (Extended version)*, `arXiv:2612.08364` (`Programming Languages / Logic in CS (cs.PL; cs.LO)`)
- **Contribution:** [#25921 — `contributions/2026-12-10_hyper_hoare_relationally/NOTE.md`](../contributions/2026-12-10_hyper_hoare_relationally/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28812` | **Verifier SHA-256:** `bf9d5874492bf0c3c3bd92869720d9433762b1292bba285cc26ec6d795795c88`
- **Verification:** **CLEAN PASS** — `python -W error verify_hyper_hoare_relationally.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true HyperHoareRelationally.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact program-logic suites confirming bounded trace allocation invariants, loop-free weakest preconditions over 49 state pairs, and refutation witnesses
- Formalized 20 Init-only Lean 4.36.0 theorems including loop_free_wp_shift, weakest_pre_reverse, and trace_length_sum_cap (ALL_ZERO_BAD)
