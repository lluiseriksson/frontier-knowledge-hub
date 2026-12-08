# Sweep #18781 — X-Cube Fracton Ground-State Degeneracy, Dobrushin Bounds & D(G) Decoherence Transitions (`arXiv:2612.10362`, Cycle #1664)

- **Date:** 2026-12-08
- **Paper:** *Coherent and incoherent deformations of non-Abelian quantum doubles and fracton codes*, `arXiv:2612.10362` (`Quantum Many-Body Physics, Fracton Topological Order & Decoherence (quant-ph, cond-mat.str-el)`)
- **Contribution:** [#17514 — `contributions/2026-12-08_quantum_double_xcube_transitions/NOTE.md`](../contributions/2026-12-08_quantum_double_xcube_transitions/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18811` | **Lemma ID:** `LEM-2026-12-08-333317023`
- **Verification:** **CLEAN PASS** — python -W error verify_quantum_double_xcube_transitions.py -> CHECKS=12896/12896, OVERALL: ALL PASS; lean -DwarningAsError=true QuantumDoubleXcubeTransitions.lean -> 20 theorems, 0 sorry, ALL_ZERO_BAD (SHA-256 `afa156aa0f3e3b384be054563bc7da5311c2674624df6e1f318137092014e5dd`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact GF(2) verification of Proposition prop:xcube-ranks on L-tori confirming dim ker M = 3L - 2, rank M = L^3 - 3L + 2, rank H_Z = 2L^3 - 3L + 1, and log_2 GSD = 6L - 3
Exact rational verification of Dobrushin uniqueness contraction rho_X <= 36 tanh(a_*/2) <= 36/41 < 1 and D(G) order-4 phase transition dichotomy across finite non-Abelian groups
Constructive Lean 4.36.0 formalization including xcube_ker_plus_rank_M (dim ker M + rank M = L^3 for L >= 3) and planar relation counts
