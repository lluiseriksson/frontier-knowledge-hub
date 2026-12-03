/-!
# Non-Invertible Symmetry in the Soft Limit: Dyon DSZ & Witten-Effect Invariance (arXiv:2612.02614)
Original paper: Jonah Berean-Dutcher, Nathan Castet, and Julio Parra-Martinez,
*Non-Invertible Symmetry in the Soft Limit*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Witten-effect axion-shift invariance of the Dirac--Schwinger--Zwanziger (DSZ)
   dyon quantization pairing: shifting electric charges `(e1, m1) -> (e1 + k*m1, m1)` and
   `(e2, m2) -> (e2 + k*m2, m2)` leaves `e1 * m2 - m1 * e2` IDENTICALLY INVARIANT for all `k : Int`!
2. Zero-axiom `[]` `(Dirac monopole (1,0),(0,1) pairing = 1; dyon (2,1),(3,2) pairing = 1)` kernel.
-/

theorem witten_effect_dsz_pairing_invariant_universal (e1 m1 e2 m2 k : Int) :
    (e1 + k * m1) * m2 - m1 * (e2 + k * m2) = e1 * m2 - m1 * e2 := by
  rw [Int.add_mul, Int.mul_add]
  have h1 : (k * m1) * m2 = m1 * (k * m2) := by
    rw [Int.mul_assoc k m1 m2, Int.mul_left_comm k m1 m2]
  rw [h1]
  omega

theorem noninv_soft_dyon_kernel :
    (((1 + 7 * 0) * 1 - 0 * (0 + 7 * 1) : Int) = 1) ∧
    (((2 + 3 * 1) * 2 - 1 * (3 + 3 * 2) : Int) = 1) :=
  ⟨rfl, rfl⟩

#print axioms witten_effect_dsz_pairing_invariant_universal
#print axioms noninv_soft_dyon_kernel
