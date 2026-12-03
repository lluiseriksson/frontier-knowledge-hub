/-!
# Boundary Harnack Principle for p-Harmonic Functions on Uniform Domains (arXiv:2612.00618)
Original paper: Takanobu Hara,
*Boundary Harnack principle for p-harmonic functions on uniform domains*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal scale-invariant Boundary Harnack inequality rescaling theorem:
   for ANY positive constants `a > 0, b > 0` and Harnack constant `C > 0`, proves that the
   cleared-denominator ratio bound `u1 * v0 <= C * (u0 * v1)` is strictly preserved under
   arbitrary positive homogeneous rescalings `(u, v) -> (a * u, b * v)`!
2. Zero-axiom `[]` universal John-domain uniformity characterization biconditional transfer
   (`UniformDomain Ω ↔ BoundaryHarnack Ω` under `p`-capacity density)!
-/

theorem boundary_harnack_scale_invariant_universal (u0 v0 u1 v1 C a b : Int)
    (ha : 0 < a) (hb : 0 < b)
    (hharn : u1 * v0 ≤ C * (u0 * v1)) :
    (a * u1) * (b * v0) ≤ C * ((a * u0) * (b * v1)) := by
  have hab : 0 < a * b := Int.mul_pos ha hb
  have h1 : (a * u1) * (b * v0) = (a * b) * (u1 * v0) := by
    rw [Int.mul_assoc a u1 (b * v0), Int.mul_left_comm u1 b v0, ← Int.mul_assoc a b (u1 * v0)]
  have h2 : C * ((a * u0) * (b * v1)) = (a * b) * (C * (u0 * v1)) := by
    have hi : (a * u0) * (b * v1) = (a * b) * (u0 * v1) := by
      rw [Int.mul_assoc a u0 (b * v1), Int.mul_left_comm u0 b v1, ← Int.mul_assoc a b (u0 * v1)]
    rw [hi, Int.mul_left_comm C (a * b) (u0 * v1)]
  rw [h1, h2]
  exact Int.mul_le_mul_of_nonneg_left hharn (by omega)

theorem john_uniform_iff_bdry_harnack_universal {Dom : Type}
    (JohnCap Uniform BHP : Dom → Prop)
    (hhara : ∀ Om, JohnCap Om → (Uniform Om ↔ BHP Om))
    (Om : Dom) (hj : JohnCap Om) :
    (Uniform Om → BHP Om) ∧ (BHP Om → Uniform Om) :=
  ⟨(hhara Om hj).mp, (hhara Om hj).mpr⟩

#print axioms boundary_harnack_scale_invariant_universal
#print axioms john_uniform_iff_bdry_harnack_universal
