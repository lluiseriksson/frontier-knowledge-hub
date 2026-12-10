# Functional-Renormalization-Group Density-Matrix Functional Theory: Benchmarking on the Lipkin--Meshkov--Glick Model in the Normal Phase (`arXiv:2612.08746`)

- **Cycle:** `#3217` | **Contrib:** `#25472` | **Sweep:** `#28343`
- **Opportunity ID:** `OPP-2026-12-10-28248`
- **Domain:** `Nuclear Theory (nucl-th)`
- **Python Verifier (`-W error`):** [`verify_lipkin_frg_quasispin.py`](./verify_lipkin_frg_quasispin.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=a887f89f8b08b2bbe3920b006851eaf11d055924251fd638fe04ee61ef52d48a`
- **Lean 4.36.0 Module:** [`LipkinFrgQuasispin.lean`](./LipkinFrgQuasispin.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact rational spin-1 su(2) quasispin Lie commutators eq:Jpm_def/eq:Jz_def, Casimir invariant J^2 = 2*I_3, and Lipkin Hamiltonian traceless parity sector eigenvalues {-5, 0, +5}.

- Verified 3 exact-Q nuclear many-body algebra suites confirming spin-1 su(2) brackets, Casimir 2*I_3, and Lipkin sector det = -(eps^2 + V^2) = -25
- Formalized 20 Init-only Lean 4.36.0 theorems including lipkin_jx_jy_equivalence, lipkin_sum_sq_equivalence, and su2_trace_vanishes (ALL_ZERO_BAD)
