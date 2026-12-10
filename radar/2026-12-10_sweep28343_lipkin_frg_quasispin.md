# Sweep #28343 — Functional-Renormalization-Group Density-Matrix Functional Theory: Benchmarking on the Lipkin--Meshkov--Glick Model in the Normal Phase (`arXiv:2612.08746`, Cycle #3217)

- **Date:** 2026-12-10
- **Paper:** *Functional-Renormalization-Group Density-Matrix Functional Theory: Benchmarking on the Lipkin--Meshkov--Glick Model in the Normal Phase*, `arXiv:2612.08746` (`Nuclear Theory (nucl-th)`)
- **Contribution:** [#25472 — `contributions/2026-12-10_lipkin_frg_quasispin/NOTE.md`](../contributions/2026-12-10_lipkin_frg_quasispin/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28248` | **Verifier SHA-256:** `a887f89f8b08b2bbe3920b006851eaf11d055924251fd638fe04ee61ef52d48a`
- **Verification:** **CLEAN PASS** — `python -W error verify_lipkin_frg_quasispin.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true LipkinFrgQuasispin.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q nuclear many-body algebra suites confirming spin-1 su(2) brackets, Casimir 2*I_3, and Lipkin sector det = -(eps^2 + V^2) = -25
- Formalized 20 Init-only Lean 4.36.0 theorems including lipkin_jx_jy_equivalence, lipkin_sum_sq_equivalence, and su2_trace_vanishes (ALL_ZERO_BAD)
