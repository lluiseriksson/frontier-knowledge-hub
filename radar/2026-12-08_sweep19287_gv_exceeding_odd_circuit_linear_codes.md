# Sweep #19287 — Linear Codes Exceeding Gilbert-Varshamov via Odd-Circuit Elimination (`arXiv:2612.08065`, Cycle #1725)

- **Date:** 2026-12-08
- **Paper:** *Linear codes exceeding the Gilbert-Varshamov bound*, `arXiv:2612.08065` (`Coding Theory, Fourier Analysis on the Hypercube & Combinatorics (cs.IT, math.CO)`)
- **Contribution:** [#17896 — `contributions/2026-12-08_gv_exceeding_odd_circuit_linear_codes/NOTE.md`](../contributions/2026-12-08_gv_exceeding_odd_circuit_linear_codes/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19317` | **Lemma ID:** `LEM-2026-12-08-333317084`
- **Verification:** **CLEAN PASS** — python -W error verify_gv_exceeding_odd_circuit_linear_codes.py -> CHECKS=1033/1033, OVERALL: ALL PASS; lean -DwarningAsError=true GvExceedingOddCircuitLinearCodes.lean -> 20 theorems, 0 sorry, ALL_ZERO_BAD (SHA-256 `b6d812302b22306883d4b0a449bdcecd22d377af1fa46c240b7d32d8549b8649`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exhaustive Walsh-Hadamard orthogonality (<chi_y, chi_z> = 2^n delta_{y,z}) and punctured Hamming ball Fourier expectation E_y[mu_hat(y)] = 0 & Parseval identity over F_2^5
Constructive GF(2) odd-circuit-free kernel elimination: when K_0 has no odd minimal linearly dependent subset, a single linear row v with v*k = 1 clears K_0 at cost of 1 codimension bit
Formalized Hamming sphere volumes, parity codimension halving 2^{n-r-1}*2 = 2^{n-r}, GV n-factor beat inequality, and Walsh character checks across 20 Lean 4.36.0 theorems
