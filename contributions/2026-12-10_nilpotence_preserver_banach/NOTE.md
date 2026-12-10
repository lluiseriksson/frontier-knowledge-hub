# R-linear preservers of nilpotence and quasinilpotence in semisimple Banach algebras (`arXiv:2612.08409`)

- **Cycle:** `#3326` | **Contrib:** `#25911` | **Sweep:** `#28897`
- **Opportunity ID:** `OPP-2026-12-10-28802`
- **Domain:** `Functional Analysis / Operator Algebras / Spectral Theory (math.FA; math.OA; math.SP)`
- **Python Verifier (`-W error`):** [`verify_nilpotence_preserver_banach.py`](./verify_nilpotence_preserver_banach.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=4381fb84d9efcb7c543f33567335ca188252ae6efadf8fbb1123f89fc0d62e08`
- **Lean 4.36.0 Module:** [`NilpotencePreserverBanach.lean`](./NilpotencePreserverBanach.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies semisimple matrix algebra Z(M_2) cap Nil(M_2) = {0} and transpose commutator [T(A^2), T(A)] = 0 (eq:centrenilzero, eq:comm), upper-triangular radical coset closure r + Nil(C) = Nil(C) (nilkernel), and similarity nilpotence preservation.

- Verified 3 exact-Q operator-algebra suites confirming center-nilpotent triviality, transpose preserver commutativity, and radical invariance
- Formalized 20 Init-only Lean 4.36.0 theorems including trace_zero_det_zero_sq, center_nilpotent_zero_square, and commutator_power_vanishes (ALL_ZERO_BAD)
