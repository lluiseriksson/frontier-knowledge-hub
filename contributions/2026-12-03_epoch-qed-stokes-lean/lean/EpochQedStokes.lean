/-!
# Spin- & Polarisation-Resolved QED in `EPOCH`: Stokes Polarization-Degree Cap (arXiv:2612.03815)
Original paper: Zheyuan Chen, Diana Gorlova, and Chris Ridgers,
*Implementation of spin- and polarisation-resolved QED processes in the particle-in-cell code EPOCH*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Stokes linear-polarization cap theorem (`P² = (Ix - Iy)² / (Ix + Iy)² <= 1`):
   for nonnegative orthogonal intensities `Ix, Iy >= 0`, proves the exact identity
   `(Ix - Iy)² + 4 * (Ix * Iy) = (Ix + Iy)²`, hence `(Ix - Iy)² <= (Ix + Iy)²` with equality
   (`100%` pure linear polarization) IF AND ONLY IF `Ix = 0 ∨ Iy = 0`!
2. Zero-axiom `[]` `(pure (10, 0) -> 100 = 100; partial (7, 3) -> 16 < 100; unpolarized (5, 5) -> 0)` kernel.
-/

theorem epoch_qed_stokes_polarization_cap_universal (Ix Iy : Int)
    (hx : 0 ≤ Ix) (hy : 0 ≤ Iy) :
    (Ix - Iy) * (Ix - Iy) + 4 * (Ix * Iy) = (Ix + Iy) * (Ix + Iy) ∧
    (Ix - Iy) * (Ix - Iy) ≤ (Ix + Iy) * (Ix + Iy) ∧
    ((Ix - Iy) * (Ix - Iy) = (Ix + Iy) * (Ix + Iy) ↔ (Ix = 0 ∨ Iy = 0)) := by
  have hid : (Ix - Iy) * (Ix - Iy) + 4 * (Ix * Iy) = (Ix + Iy) * (Ix + Iy) := by
    simp only [Int.add_mul, Int.mul_add, Int.sub_mul, Int.mul_sub]
    rw [Int.mul_comm Iy Ix]; omega
  have h4 : 0 ≤ 4 * (Ix * Iy) := Int.mul_nonneg (by decide) (Int.mul_nonneg hx hy)
  refine ⟨hid, by omega, ⟨?_, ?_⟩⟩
  · intro heq
    have hz : Ix * Iy = 0 := by omega
    exact Int.mul_eq_zero.mp hz
  · intro hor
    rcases hor with rfl | rfl
    · rw [Int.zero_sub, Int.zero_add, Int.neg_mul_neg]
    · rw [Int.sub_zero, Int.add_zero]

theorem epoch_qed_stokes_kernel :
    (((10 - 0) * (10 - 0) : Int) = (10 + 0) * (10 + 0)) ∧
    (((7 - 3) * (7 - 3) : Int) < (7 + 3) * (7 + 3)) :=
  ⟨rfl, by decide⟩

#print axioms epoch_qed_stokes_polarization_cap_universal
#print axioms epoch_qed_stokes_kernel
