/-!
# Laser-Driven Lightsail Instabilities: Flutter Mode-Merging & Divergence Map (arXiv:2612.02138)
Original paper: Alexander Itin,
*Slow passage through instabilities and resonances in laser-driven lightsails*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 2-mode non-conservative stiffness discriminant identity:
   `(k1 + k2)^2 - 4 * (k1 * k2 - c^2 + a^2) = (k1 - k2)^2 + 4 * (c^2 - a^2)`,
   showing that purely conservative symmetric coupling (`a = 0`) NEVER exhibits
   flutter (`Delta = (k1 - k2)^2 + 4*c^2 >= 0`), whereas antisymmetric non-conservative
   radiation-pressure torque (`a != 0`) drives flutter when `4*a^2 > (k1 - k2)^2 + 4*c^2`!
2. Universal divergence threshold: for `k1, k2 > 0` and `a = 0`, `det K = k1*k2 - c^2 < 0`
   iff `k1 * k2 < c^2`.
3. Zero-axiom `[]` flutter onset `(k1=5, k2=1, a=1,2,3 -> Delta=12, 0, -20)` kernel.
-/

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  match Int.decLe 0 x with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse h =>
    have hn : 0 ≤ -x := by omega
    have hm : 0 ≤ (-x) * (-x) := Int.mul_nonneg hn hn
    rwa [Int.neg_mul_neg] at hm

theorem lightsail_flutter_discriminant_identity_universal (k1 k2 c a : Int) :
    (k1 + k2) * (k1 + k2) - 4 * (k1 * k2 - c * c + a * a) =
      (k1 - k2) * (k1 - k2) + 4 * (c * c - a * a) ∧
    0 ≤ (k1 - k2) * (k1 - k2) + 4 * (c * c) := by
  have hid : (k1 + k2) * (k1 + k2) - 4 * (k1 * k2 - c * c + a * a) =
      (k1 - k2) * (k1 - k2) + 4 * (c * c - a * a) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have hc : k2 * k1 = k1 * k2 := Int.mul_comm k2 k1
    rw [hc]
    omega
  have h1 : 0 ≤ (k1 - k2) * (k1 - k2) := sq_nonneg _
  have h2 : 0 ≤ c * c := sq_nonneg c
  exact ⟨hid, by omega⟩

theorem lightsail_divergence_criterion_universal (k1 k2 c : Int) :
    (k1 * k2 - c * c < 0) ↔ (k1 * k2 < c * c) := by
  exact ⟨by omega, by omega⟩

theorem lightsail_flutter_divergence_kernel :
    (((5 - 1 : Int) * (5 - 1) - 4 * (1 * 1) = 12) ∧
     ((5 - 1 : Int) * (5 - 1) - 4 * (2 * 2) = 0) ∧
     ((5 - 1 : Int) * (5 - 1) - 4 * (3 * 3) = -20)) :=
  ⟨rfl, rfl, rfl⟩

#print axioms lightsail_flutter_discriminant_identity_universal
#print axioms lightsail_divergence_criterion_universal
#print axioms lightsail_flutter_divergence_kernel
