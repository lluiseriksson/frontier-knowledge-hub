# Sweep #7452 — Grover Depth-Constrained Cost Frontier (`arXiv:2611.41529`, Cycle #540)

- **Date:** 2026-12-05
- **Paper:** *Machine-Checked Depth-Constrained Costs for Grover Attacks on AES and SHA-2*, `arXiv:2611.41529` (`Quantum Cryptanalysis / Resource Estimation`)
- **Contribution:** [#7190 — `contributions/2026-12-05_grover_depth_cost_frontier/NOTE.md`](../contributions/2026-12-05_grover_depth_cost_frontier/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-7477` | **Lemma ID:** `LEM-2026-12-05-333315900`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float cert PASS (`TOTAL_CHECKS=416`) + Lean 4.36.0 (`20` thms, `0 sorry`, `0` bad axioms) (SHA-256 `a4f62731708cb58ff67718eeaeba7a9fadf21b8b282ccb3ec93051810ee0a554`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
20 zero-axiom constructive Lean 4.36.0 theorems formalizing Zalka-conditional work conservation, m*(D) minimality, constant-factor squaring ratio bounds, exact AES-128 MAXDEPTH counts, FIPS-197 SubWord schedule, 1.22^2 bracket, and ASAP disjoint frame invariance
Verified 115-gate Boyar-Peralta AES S-box SLP (32 AND, 79 XOR, 4 XNOR; 202 reversible gates on 123 qubits) matches GF(2^8) 0x11B inversion + 0x63 affine map on all 256 bytes, while one-sided bit reversal matches only 16/256
Confirmed FIPS-197 key-schedule SubWord counts (10/8/13 -> 200/224/276 S-boxes -> 25,600/28,672/35,328 forward S-box T-gates) and exact (pi/4)*2^64 rounding = 14488038916154245685
