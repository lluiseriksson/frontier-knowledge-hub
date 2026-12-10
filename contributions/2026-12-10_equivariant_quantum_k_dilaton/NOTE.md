# Permutation-equivariant String and Dilaton equations in quantum K-theory (`arXiv:2612.09614`)

- **Cycle:** `#2883` | **Contrib:** `#23648` | **Sweep:** `#26229`
- **Opportunity ID:** `OPP-2026-12-10-26134`
- **Domain:** `Algebraic Geometry & Equivariant K-Theory, Quantum K-Theory (math.AG)`
- **Python Verifier (`-W error`):** [`verify_quantum_k_string_dilaton.py`](./verify_quantum_k_string_dilaton.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=02638b3c3602166e9c6a40f68e40ed06b3405309a2580453e884482af0d83f38`
- **Lean 4.36.0 Module:** [`QuantumKTheoryStringDilaton.lean`](./QuantumKTheoryStringDilaton.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies equivariant generating series P_n(q) = 1/prod_{j=2}^n (1-q^j) against partitions without 1 up to q^{12}, Bell set-partition factorial & Mobius identities for n=1..4, and P_4(1/2)=512/315.

- Verified 3 exact formal power-series & set-partition suites covering P_n(q) Euler series, cycle-index sum n! across Bell(0..4)=[1,1,2,5,15], and Mobius delta_{n,1} cancellation
- Formalized 20 Init-only Lean 4.36.0 theorems including pn_denom_n4_half, mobius_gluing_cancel_n4, and bell_counts_0_4 (ALL_ZERO_BAD)
