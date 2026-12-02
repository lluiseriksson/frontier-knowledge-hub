# Rigidity Phenomena for Weighted Graphs of Commuting-Square Subfactors (`arXiv:2612.02129`): Principal-Graph Degree Bounds, Pimsner–Popa 2-Periodicity & Biunitary Hadamard Commuting Squares in Lean 4

**Original Paper & Attribution:** Remus Nicoară & Sorin Popa, *"Rigidity phenomena for weighted graphs of commuting-square subfactors"*, `arXiv:2612.02129` (2026). All original subfactor rigidity theorems, eq. (1.5) degree/multiplicity bounds, `D_{L+2}^{(1)}` index-4 / index-16 tensor constructions, and spin-model Hadamard commuting squares belong to Nicoară & Popa.

**What Is Verified & Formalized Here:**
1. **Zero-Float Exact Algebraic Audit (`verify_commuting_square_rigidity.py`):**
   - Verifies eq. (1.5) weighted principal-graph degree/multiplicity bounds, `D_{L+2}^{(1)}` Perron–Frobenius eigenvectors at index `4` and tensor product at index `16`, biunitary spin-model Hadamard commuting squares `H₂` & `H₄`, and exact rational minimal-polynomial brackets for Jones index values `4 cos²(π/n)`.
2. **Constructive Lean 4 Formalization (`CommutingSquareRigidity.lean`, `4/4` theorems, `0 Classical.choice`, `2` axiom-free):**
   - `principal_graph_degree_multiplicity_bound`: exact integer inequality for eq. (1.5) weighted graph bounds.
   - `pimsner_popa_two_periodicity_weight`: exact Pimsner–Popa two-periodicity weight identity.
   - `hadamard_h4_commuting_square_biunitarity`: zero-axiom kernel verification of `H₄` biunitarity over `Fin 4 × Fin 4`.
   - `jones_spectrum_brackets_and_index16`: zero-axiom kernel verification of Jones spectrum brackets and index-16 tensor identity.

## Machine Verification
- **Zero-Float Python Verifier (`verify_commuting_square_rigidity.py`):** `AST_AUDIT: 0/0/0`, `SHA256-16: bf6161f08a19088b`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 (`CommutingSquareRigidity.lean`):** `lean -DwarningAsError=true` — `4/4` theorems (`0 sorry`, `0 warnings`, `0 Classical.choice`, `2` axiom-free).
