# Sweep #6064 — O(p^-1) Scaling Law for Counterdiabatic QAOA (`arXiv:2612.04812`, Cycle #434)

- **Date:** 2026-12-05
- **Paper:** *An O(p^{-1}) Scaling Law for Counterdiabatic-Inspired QAOA*, `arXiv:2612.04812` (`quant-ph`)
- **Contribution:** [#5888 — `contributions/2026-12-05_cd_qaoa_scaling_law/NOTE.md`](../contributions/2026-12-05_cd_qaoa_scaling_law/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-6089` | **Lemma ID:** `LEM-2026-12-05-333315794`
- **Verification:** **CLEAN PASS** — OVERALL: ALL PASS (python -W error, zero floats, 20 Lean thms, 0 sorry, 0 Classical.choice) (SHA-256 `afb09261f5eb92edb58d681237e13549324a604f5f10e552c255341536746e3d`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified exact 4x4 Q[i] matrix O(tau^2) BCH generator matching between e^{-i*beta*H_M} e^{-i*gamma*H_C} and F_tau on the asymmetric 2-qubit Ising Hamiltonian (gap = 1, unique ground state |01>).
Exhaustively verified across all 8 ([7,4,3]), 16 ([7,3,4]), and 16 ([8,4,4]) syndromes that every global maximizer of C_hat (eta=4, alpha=1) achieves exact minimum Hamming weight, plus W_i Pauli indicator truth table.
Proved Weyl gap preservation, AM-GM Trotter variance 4ab <= (a+b)^2, and O(p^{-1}) <= O(p^{-2/3}) dominance in 20 zero-axiom Lean 4.36.0 theorems.
