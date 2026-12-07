# Sweep #17675 — Nonlocal Sampling Games & Verification of Quantum Sampling (`arXiv:2612.07873`, Cycle #1448)

- **Date:** 2026-12-07
- **Paper:** *Nonlocal Sampling Games and Classical Verification of Quantum Sampling*, `arXiv:2612.07873` (`quant-ph / cs.CC / cs.CR`)
- **Contribution:** [#16528 — `contributions/2026-12-07_nonlocal_sampling_games_cvqc/NOTE.md`](../contributions/2026-12-07_nonlocal_sampling_games_cvqc/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-17705` | **Lemma ID:** `LEM-2026-12-07-333316807`
- **Verification:** **CLEAN PASS** — 20/20 Lean 4.36.0 zero-axiom theorems + exact Fraction TV-metric, Pauli twirl & isometry verifier (SHA-256 `7739d35ff4ec83d6e1cd901a5b72838d9110d3b622a5508d4eee4494fe764227`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Formalized nonlocal sampling games and sampling self-tests certifying output distributions in total variation distance rather than states alone.
Constructed the universal Hamiltonian Sampling Game from Feynman-Kitaev XZ-Hamiltonians for classical 2-prover (unconditional) and 1-prover (OSP/TCF) verification of SampBQP.
Proved an effective Gowers-Hatami rounding theorem constructing an efficient isometry V with f(g) ~ V^dagger R(g) V.
