# Sweep #26243 — Finite Bases and Direct-Control Circuits for Guarded Clones of Many-Valued Operations (`arXiv:2612.09573`, Cycle #2897)

- **Date:** 2026-12-10
- **Paper:** *Finite Bases and Direct-Control Circuits for Guarded Clones of Many-Valued Operations*, `arXiv:2612.09573` (`Universal Algebra & Many-Valued Logic (math.LO)`)
- **Contribution:** [#23662 — `contributions/2026-12-10_guarded_clones_many_valued/NOTE.md`](../contributions/2026-12-10_guarded_clones_many_valued/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26148` | **Verifier SHA-256:** `e8ac35c572ba9cfce73e7cfcc371bb030d2891205ed9d70438f61f8f2f76ca22`
- **Verification:** **CLEAN PASS** — `python -W error verify_guarded_clones.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true GuardedClonesManyValued.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact combinatorial suites covering brute-force vs formula match on |F_S cap P_k(n)|, non-existence of guarded majority on k=2,3, and binary guard lifts
- Formalized 20 Init-only Lean 4.36.0 theorems including majority_excludes_guarded_bool, choice_fn_excludes_guard_sel, and control_cone_fanin_bound (ALL_ZERO_BAD)
