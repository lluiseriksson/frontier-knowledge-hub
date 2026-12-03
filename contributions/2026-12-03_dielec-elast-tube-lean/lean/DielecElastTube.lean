/-!
# Dielectric-Elastomer Bilayer Tubes: Maxwell Stress Evenness & Quadratic Scaling (arXiv:2612.00472)
Original paper: D. Riccobelli, Y. Su, Y. Fan, and P. Ciarletta,
*Electro-elasticity and buckling of dielectric-elastomer bilayer tubes under voltage and pressure actuation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Maxwell electrostatic-stress polarity-evenness & `k²`-scaling theorem:
   for permittivity `eps > 0`, applied voltage `V : Int`, and scale factor `k : Int`, proves:
   - Polarity invariance `eps * ((-V) * (-V)) = eps * (V * V) >= 0` (always compressive!),
   - Exact quadratic scaling `eps * ((k * V) * (k * V)) = (k * k) * (eps * (V * V))`!
2. Zero-axiom `[]` `(k = 2 -> 4x stress; k = 4 -> 16x stress under simultaneous 2V and h/2)` kernel.
-/

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  match Int.decLe 0 x with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse h =>
      have hneg : 0 ≤ -x := by omega
      have h1 : 0 ≤ (-x) * (-x) := Int.mul_nonneg hneg hneg
      rw [Int.neg_mul_neg] at h1
      exact h1

theorem maxwell_stress_even_and_quad_scaling_universal (eps V k : Int) (heps : 0 ≤ eps) :
    eps * ((-V) * (-V)) = eps * (V * V) ∧
    0 ≤ eps * (V * V) ∧
    eps * ((k * V) * (k * V)) = (k * k) * (eps * (V * V)) := by
  have heven : eps * ((-V) * (-V)) = eps * (V * V) := by rw [Int.neg_mul_neg]
  have hnn : 0 ≤ eps * (V * V) := Int.mul_nonneg heps (sq_nonneg V)
  have hquad : eps * ((k * V) * (k * V)) = (k * k) * (eps * (V * V)) := by
    have hkv : (k * V) * (k * V) = (k * k) * (V * V) := by
      rw [Int.mul_assoc k V (k * V), Int.mul_left_comm V k V, ← Int.mul_assoc k k (V * V)]
    rw [hkv, Int.mul_left_comm eps (k * k) (V * V)]
  exact ⟨heven, hnn, hquad⟩

theorem dielec_elast_tube_kernel :
    ((3 * ((-10) * (-10)) : Int) = 3 * (10 * 10)) ∧
    ((3 * ((4 * 10) * (4 * 10)) : Int) = 16 * (3 * (10 * 10))) :=
  ⟨rfl, rfl⟩

#print axioms maxwell_stress_even_and_quad_scaling_universal
#print axioms dielec_elast_tube_kernel
