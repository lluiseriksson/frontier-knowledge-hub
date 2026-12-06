# Sweep #10850 — Algebraic L-Theory Classification L_{-n}(Z/p) of Pauli Stabilizer Codes & Clifford QCA Bulk-Boundary (`arXiv:2604.24847`, Cycle #853)

- **Date:** 2026-12-06
- **Paper:** *The Classification of Pauli Stabilizer Codes: A Lattice and Continuum Treatise*, `arXiv:2604.24847` (`Algebraic L-Theory, Pauli Stabilizer Codes & Clifford QCA Bulk-Boundary Duality`)
- **Contribution:** [#10301 — `contributions/2026-12-06_yang_yu_pauli_stabilizer_l_theory/NOTE.md`](../contributions/2026-12-06_yang_yu_pauli_stabilizer_l_theory/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-10880` | **Lemma ID:** `LEM-2026-12-06-333316212`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_yang_yu_pauli_stabilizer_l_theory.py`, `-W error`, 78 exact Laurent-ring/symplectic/Witt-L-group checks, sha256 `5061a92f04e2330f384b6e720b44dc2ea242d2f1ffb9178a484c130de3650328`) + Lean 4.36.0 (`YangYuPauliStabilizerLTheory.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `5061a92f04e2330f384b6e720b44dc2ea242d2f1ffb9178a484c130de3650328`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Algebraic L-theory classification (Theorem mainthm): (n-1)d mobile stabilizer codes (n>=4) are classified by L_{-n}(Z/p).
- Clifford QCA correspondence (Corollary cor:cliffordPS): equivalence classes of (n-1)d codes equal n-dimensional Clifford QCA classes.
- Lattice-continuum separation: invertible stabilizer phases admit gapped boundaries in all dimensions, whereas framed invertible TQFTs allow them only in 6d.
