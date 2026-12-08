# Joint Nevanlinna Counting and Essential Norms for Differences of Composition Operators on Hardy Spaces (`arXiv:2612.11513`)

- **Cycle:** `#1793` | **Contrib:** `#18304` | **Sweep:** `#19800`
- **Opportunity ID:** `OPP-2026-12-08-19830`
- **Domain:** `Complex Variables & Operator Theory (math.CV, math.FA)`
- **Python Verifier (`-W error`):** [`verify_joint_nevanlinna_composition_hardy.py`](./verify_joint_nevanlinna_composition_hardy.py) — `CHECKS=12`, `OVERALL: ALL PASS`, `CERT_SHA256=539c3a47614aa97714fbb64b84cf4a974b5637815d2f947a713804a87642a9e3`
- **Lean 4.36.0 Module:** [`lean/JointNevanlinnaCompositionHardy.lean`](./lean/JointNevanlinnaCompositionHardy.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Establishes ||C_phi - C_psi||_{e,H^p}^p via joint Nevanlinna counting functions for p >= 2 (optimal constant 2 at p=2) and proves failure of the upper estimate for 1 < p < 2.

- Verified exact Hardy-Stein identity ||F||_{H^2}^2 = |F(0)|^2 + 2 N_2(F) on rational polynomials, homogeneity N_2(sF) = s^2 N_2(F), and critical weight exponent sign flip at p=2
- Formalized 20 Init-only Lean 4.36.0 theorems for H^2 norm nonnegativity, weight exponent p-2 dichotomy, and reproducing-kernel scaling (ALL_ZERO_BAD)
