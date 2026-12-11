# q-Mullineux involution from quantum monodromy (`arXiv:2612.17214`)

- **Cycle:** `#3559` | **Contrib:** `#27674` | **Sweep:** `#30910`
- **Opportunity ID:** `OPP-2026-12-11-30370`
- **Domain:** `Representation Theory (math.RT); Mathematical Physics (math-ph); Algebraic Geometry (math.AG); Combinatorics (math.CO); Quantum Algebra (math.QA)`
- **Python Verifier (`-W error`):** [`verify_q_mullineux_quantum_monodromy.py`](./verify_q_mullineux_quantum_monodromy.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=2b103eb8172e44fe877c86c5998916a95c25678061d45b9eff56c6fb60245d1c`
- **Lean 4.36.0 Module:** [`QMullineuxQuantumMonodromy.lean`](./QMullineuxQuantumMonodromy.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies level-one quantum Fock space & Hilbert-scheme half-monodromy B = H^2 (eq:hN, eq:heis, polyprop): total addable-minus-removable charge sum_{i mod n} eta_i(lam) = 1, geometric Heisenberg level sum_{j=0}^{n-1} q^{-2rj}, and H^2 eigenvalue squaring.

- Verified 3 exact-Q quantum-algebra suites confirming residue charge invariance sum eta_i = 1, Heisenberg commutator polynomial identity, and H^2 = B
- Formalized 20 Init-only Lean 4.36.0 theorems including eta_residue_sum_three, heisenberg_geom_series_two, and monodromy_eigenvalue_exponent (ALL_ZERO_BAD)
