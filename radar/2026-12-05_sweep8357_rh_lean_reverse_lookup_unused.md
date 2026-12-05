# Sweep #8357 — Reverse Lookup Reliability in RH Lean 4 (`arXiv:2611.37167`, Cycle #576)

- **Date:** 2026-12-05
- **Paper:** *"Not Used Elsewhere" Is Not "Unused" in a Lean Formalization of the Riemann Hypothesis: Reverse Lookup Against the Compiled Index, Based on Eduinformatics*, `arXiv:2611.37167` (`Formal Verification Engineering / Lean 4 Compiled Index / Capture-Recapture`)
- **Contribution:** [#8073 — `contributions/2026-12-05_rh_lean_reverse_lookup_unused/NOTE.md`](../contributions/2026-12-05_rh_lean_reverse_lookup_unused/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-8387` | **Lemma ID:** `LEM-2026-12-05-333315936`
- **Verification:** **CLEAN PASS** — verify_rh_lean_reverse_lookup_unused.py + RhLeanReverseLookupUnused.lean (20 theorems, 0 sorry, 0 Classical.choice, 0 Quot.sound) (SHA-256 `6b3b26aa88d361962626e91f7f5265c6ae23c843c2316550d0e687f275cd1687`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified e497a66 compiled index counts: 47,780/47,885 modules, 871,784 real declarations, 454,574 without cross-file use (438,545 = 96.5% used same-file only, 16,029 = 1.8% true zero) and 40e56bab02 pre-consolidation invariance (only 211 shifts).
Proved the constructive Nat identity (C*T)*(M+1) = ((C+1)*(T+1)-(M+1))*M + (C-M)*(T-M), establishing N_C/C <= N_LP/C = 1/precision for all M <= min(C,T) independently of recall.
Passed 999 pure-stdlib exact checks across all 7 rows of Table 2 plus 20 zero-axiom Lean 4.36.0 theorems (-DwarningAsError=true, 0 Quot.sound).
