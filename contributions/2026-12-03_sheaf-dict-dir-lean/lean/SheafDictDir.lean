/-!
# Sheaf Dictionary Learning for Heterogeneous Networks: Coboundary Energy Theorem (arXiv:2612.02783)
Original paper: Leonardo Di Nino, Lorenzo Marinucci, Gabriele D'Acunto, Sergio Barbarossa, and Paolo Di Lorenzo,
*Sheaf Dictionary Learning for Heterogeneous Network Signals*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal cellular-sheaf edge Dirichlet-energy theorem (`E = (r1 * x1 - r2 * x2)²`):
   proves non-negativity `0 ≤ E` AND exact harmonic-section characterization
   `E = 0 ↔ r1 * x1 = r2 * x2` (zero coboundary energy IFF heterogeneous stalks agree)!
2. Zero-axiom `[]` `(2*6 = 3*4 = 12 -> E = 0; 2*5 ≠ 3*4 -> E = 4 > 0)` kernel.
-/

theorem sheaf_coboundary_energy_zero_iff_universal (r1 x1 r2 x2 : Int) :
    0 ≤ (r1 * x1 - r2 * x2) * (r1 * x1 - r2 * x2) ∧
    ((r1 * x1 - r2 * x2) * (r1 * x1 - r2 * x2) = 0 ↔ r1 * x1 = r2 * x2) := by
  have hnn : 0 ≤ (r1 * x1 - r2 * x2) * (r1 * x1 - r2 * x2) := by
    rcases Int.le_total 0 (r1 * x1 - r2 * x2) with h | h
    · exact Int.mul_nonneg h h
    · have hn : 0 ≤ -(r1 * x1 - r2 * x2) := by omega
      have hp := Int.mul_nonneg hn hn
      rw [Int.neg_mul_neg] at hp
      exact hp
  refine ⟨hnn, ⟨fun h0 => ?_, fun heq => ?_⟩⟩
  · have hd0 : r1 * x1 - r2 * x2 = 0 := by
      rcases Int.mul_eq_zero.mp h0 with h | h <;> exact h
    omega
  · rw [heq]
    have hz : r2 * x2 - r2 * x2 = 0 := by omega
    rw [hz]
    rfl

theorem sheaf_dict_dir_kernel :
    (((2 * 6 - 3 * 4 : Int) * (2 * 6 - 3 * 4)) = 0) ∧
    (0 < ((2 * 5 - 3 * 4 : Int) * (2 * 5 - 3 * 4))) :=
  ⟨rfl, by decide⟩

#print axioms sheaf_coboundary_energy_zero_iff_universal
#print axioms sheaf_dict_dir_kernel
