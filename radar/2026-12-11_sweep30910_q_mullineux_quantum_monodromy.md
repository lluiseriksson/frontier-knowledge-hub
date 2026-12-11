# Sweep #30910 — q-Mullineux involution from quantum monodromy (`arXiv:2612.17214`, Cycle #3559)

- **Date:** 2026-12-11
- **Paper:** *q-Mullineux involution from quantum monodromy*, `arXiv:2612.17214` (`Representation Theory (math.RT); Mathematical Physics (math-ph); Algebraic Geometry (math.AG); Combinatorics (math.CO); Quantum Algebra (math.QA)`)
- **Contribution:** [#27674 — `contributions/2026-12-11_q_mullineux_quantum_monodromy/NOTE.md`](../contributions/2026-12-11_q_mullineux_quantum_monodromy/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30370` | **Verifier SHA-256:** `2b103eb8172e44fe877c86c5998916a95c25678061d45b9eff56c6fb60245d1c`
- **Verification:** **CLEAN PASS** — `python -W error verify_q_mullineux_quantum_monodromy.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true QMullineuxQuantumMonodromy.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q quantum-algebra suites confirming residue charge invariance sum eta_i = 1, Heisenberg commutator polynomial identity, and H^2 = B
- Formalized 20 Init-only Lean 4.36.0 theorems including eta_residue_sum_three, heisenberg_geom_series_two, and monodromy_eigenvalue_exponent (ALL_ZERO_BAD)
