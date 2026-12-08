# Sweep #18693 — Strong Quantum Mpemba Crossings & Factor-of-Two SYK_4 OTOC Rate Ratio (`arXiv:2612.09779`, Cycle #1576)

- **Date:** 2026-12-08
- **Paper:** *Strong Mpemba effect in quantum scrambling*, `arXiv:2612.09779` (`Quantum Chaos, Many-Body Scrambling & Open/Closed Relaxation (quant-ph, cond-mat.stat-mech)`)
- **Contribution:** [#17426 — `contributions/2026-12-08_quantum_scrambling_strong_mpemba/NOTE.md`](../contributions/2026-12-08_quantum_scrambling_strong_mpemba/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18723` | **Lemma ID:** `LEM-2026-12-08-333316935`
- **Verification:** **CLEAN PASS** — python -W error verify_quantum_scrambling_strong_mpemba.py -> CHECKS=174/174, OVERALL: ALL PASS; lean -DwarningAsError=true QuantumScramblingStrongMpemba.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `b6636e0d8b979c00cc4f98cc63bc31bb89c6b4d585bcb8aa23ab695547c4fbb7`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact rational verification of one-layer strong Mpemba crossing in random matching circuits at r = 1/8 (x = 3/4), giving F_A1 = 17/24 < 3/4 = F_B1
Exact Brownian spin ODE crossing derivative (beta - 2)*s*(1 - s) and anisotropy regime lambda_A = 4 > lambda_B = 2 + beta for 0 <= beta < 2
Exact algebraic verification of SYK_4 two-root bilinear squeezing F_A = F_B^2 + (1 - x^2)*G^4 enforcing asymptotic decay ratio lambda_A = 2*lambda_B
