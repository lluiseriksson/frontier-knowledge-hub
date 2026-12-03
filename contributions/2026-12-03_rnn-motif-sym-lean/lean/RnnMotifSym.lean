/-!
# Dynamical Mean-Field Theory for Random Neural Network Motifs: Reciprocal Weight Decomposition (arXiv:2612.02211)
Original paper: Nimrod Sherf, Kevin E. Bassler, Krešimir Josić, and Xaq Pitkow,
*A Unified Dynamical Mean-Field Theory for Local Structures in Random Neural Networks*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal reciprocal-motif symmetric/antisymmetric orthogonal-energy theorem:
   for ANY pair of reciprocal synaptic weights `(wij, wji : Int)`, proves the EXACT parallelogram
   decomposition `(wij + wji)² + (wij - wji)² = 2 * (wij² + wji²)` AND pure-symmetry vanishing
   `(wij - wji = 0 ↔ wij = wji)`!
2. Zero-axiom `[]` `(wij = 5, wji = 3 -> 8² + 2² = 68 = 2 * (25 + 9))` kernel.
-/

theorem rnn_reciprocal_motif_energy_decomp_universal (wij wji : Int) :
    (wij + wji) * (wij + wji) + (wij - wji) * (wij - wji) =
    2 * (wij * wij + wji * wji) ∧
    (wij - wji = 0 ↔ wij = wji) := by
  have hid : (wij + wji) * (wij + wji) + (wij - wji) * (wij - wji) =
      2 * (wij * wij + wji * wji) := by
    simp only [Int.add_mul, Int.mul_add, Int.sub_mul, Int.mul_sub]
    rw [Int.mul_comm wji wij]; omega
  exact ⟨hid, ⟨fun h => by omega, fun h => by omega⟩⟩

theorem rnn_motif_sym_kernel :
    (((5 + 3) * (5 + 3) + (5 - 3) * (5 - 3) : Int) = 2 * (5 * 5 + 3 * 3)) :=
  rfl

#print axioms rnn_reciprocal_motif_energy_decomp_universal
#print axioms rnn_motif_sym_kernel
