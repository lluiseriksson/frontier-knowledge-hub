# Sweep #7449 — Computability of states and non-computability of traces (`arXiv:2611.28337`, Cycle #537)

- **Date:** 2026-12-05
- **Paper:** *Computability of states and non-computability of traces*, `arXiv:2611.28337` (`math.OA`)
- **Contribution:** [#7187 — `contributions/2026-12-05_computable_states_noncomputable_traces/NOTE.md`](../contributions/2026-12-05_computable_states_noncomputable_traces/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-7474` | **Lemma ID:** `LEM-2026-12-05-333315897`
- **Verification:** **CLEAN PASS** — OVERALL: ALL PASS (python -W error, zero floats, 20 Lean thms, 0 sorry, 0 Classical.choice, 0 Quot.sound) (SHA-256 `f44fb08d8fff123149d789c6d65f85dd9f7a2e365921690225327760b8372488`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Built zero-float Fraction M_2(Q(i)) & 10-level Coronel-Eagle Bratteli simulator (97 exact checks) verifying Lem 3.2 clamping, Thms 3.4-3.5 evaluative bounds, I_p = [(1-b_N)/2, (1+b_N)/2] endpoint tracking, AF discriminant non-negativity, and Prop 6.1 Neumann recovery.
Audited paper3.tex (585 lines), verifying all approximation inequalities and noting minor slips (line 346 omega_a subscript, lines 375/384/392 boldA/H_phi notation, and strict decreasing condition behind AF simplicity).
Proved 20 constructive zero-axiom Lean 4.36.0 theorems (0 sorry, 0 Classical.choice, 0 Quot.sound) hitting the 9,700-theorem milestone.
