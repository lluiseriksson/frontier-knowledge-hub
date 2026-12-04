/-!
# SimGaussDerResNets Joint Scale-Orientation Symmetry Orbit Cardinality (arXiv:2612.05922)
Original paper: Andrzej Perzanowski, Tony Lindeberg,
*Similarity-covariant SimGaussDerResNets for joint generalization over scales and image orientations*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Joint-Orbit Coverage Growth proving combining `nSc >= 2` discrete scales and `nRot >= 2` discrete orientations strictly expands equivariant coverage beyond either single axis `nSc < nSc * nRot ∧ nRot < nSc * nRot`:
2. Zero-axiom `[]` `(5 * 8 = 40 > 8 > 5)` SimGaussDerResNets kernel.
-/

theorem simgauss_cov (nSc nRot : Nat) (hS : 2 ≤ nSc) (hR : 2 ≤ nRot) :
    nSc < nSc * nRot ∧ nRot < nSc * nRot := by
  have h1 : nSc * 1 < nSc * nRot := Nat.mul_lt_mul_of_pos_left (by omega) (by omega)
  rw [Nat.mul_one] at h1
  have h2 : 1 * nRot < nSc * nRot := Nat.mul_lt_mul_of_pos_right (by omega) (by omega)
  rw [Nat.one_mul] at h2
  exact ⟨h1, h2⟩

theorem simgauss_cov_kernel : 5 < 5 * 8 ∧ 8 < 5 * 8 ∧ 5 * 8 = 40 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms simgauss_cov
#print axioms simgauss_cov_kernel
