# Parameter identifiability in inverse microkinetic modeling: a synthetic multimodal benchmark (`arXiv:2612.17205`)

- **Cycle:** `#3563` | **Contrib:** `#27678` | **Sweep:** `#30914`
- **Opportunity ID:** `OPP-2026-12-11-30374`
- **Domain:** `Chemical Physics (physics.chem-ph); Data Analysis, Statistics and Probability (physics.data-an)`
- **Python Verifier (`-W error`):** [`verify_microkinetic_identifiability_benchmark.py`](./verify_microkinetic_identifiability_benchmark.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=f26fdb0324b17c6d7cdc7cf27071ec84897b38bbad52567d356e4b3ffff7cdee`
- **Lean 4.36.0 Module:** [`MicrokineticIdentifiability.lean`](./MicrokineticIdentifiability.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies synthetic catalytic microkinetic identifiability metrics across 3-step CO oxidation (Pt) + 7-step RWGS (Rh(211)) (eq:chi2): 200x barrier uncertainty ratio (3/5 eV vs 3/1000 eV), 3.48x-6.77x front-loading Fisher boost, and 43%-53% isotope-switch error reduction.

- Verified 3 exact-Q chemical-kinetics suites confirming weighted chi^2 nonnegativity, 200x rate-controlling vs downstream discrepancy, and isotope complements
- Formalized 20 Init-only Lean 4.36.0 theorems including two_catalytic_mechanisms_steps, barrier_error_ratio_200x, and isotope_drop_complement_43_57 (ALL_ZERO_BAD)
