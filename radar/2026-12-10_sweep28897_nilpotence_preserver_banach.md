# Sweep #28897 — R-linear preservers of nilpotence and quasinilpotence in semisimple Banach algebras (`arXiv:2612.08409`, Cycle #3326)

- **Date:** 2026-12-10
- **Paper:** *R-linear preservers of nilpotence and quasinilpotence in semisimple Banach algebras*, `arXiv:2612.08409` (`Functional Analysis / Operator Algebras / Spectral Theory (math.FA; math.OA; math.SP)`)
- **Contribution:** [#25911 — `contributions/2026-12-10_nilpotence_preserver_banach/NOTE.md`](../contributions/2026-12-10_nilpotence_preserver_banach/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28802` | **Verifier SHA-256:** `4381fb84d9efcb7c543f33567335ca188252ae6efadf8fbb1123f89fc0d62e08`
- **Verification:** **CLEAN PASS** — `python -W error verify_nilpotence_preserver_banach.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true NilpotencePreserverBanach.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q operator-algebra suites confirming center-nilpotent triviality, transpose preserver commutativity, and radical invariance
- Formalized 20 Init-only Lean 4.36.0 theorems including trace_zero_det_zero_sq, center_nilpotent_zero_square, and commutator_power_vanishes (ALL_ZERO_BAD)
