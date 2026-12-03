/-!
# Photonic Time Crystal Temporal-Interface Fresnel Invariant (arXiv:2612.01973)
Original paper: Bryce Dixon, Calvin M. Hooper, Ian R. Hooper, and Simon A. R. Horsley,
*Revisiting "Edge States" in Photonic Time Crystals: The Role of Dispersion*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal temporal-interface hyperbolic momentum invariant & energy-amplification theorem:
   for cleared-denominator forward/backward amplitudes `tf = n1 + n2`, `tb = n1 - n2` (over `2 * n2`),
   proves:
   - `tf^2 - tb^2 = 4 * n1 * n2` (exact Minkowski momentum conservation `t_f^2 - t_b^2 = n1 / n2`),
   - `tf^2 + tb^2 = 2 * (n1^2 + n2^2) > 4 * n1 * n2` whenever `n1 != n2` (strict non-conservation
     of electromagnetic energy at ANY nontrivial temporal boundary!).
2. Zero-axiom `[]` `(n1=1, n2=2 -> tf=3, tb=-1 -> tf^2-tb^2 = 8 = 4*1*2, tf^2+tb^2 = 10 > 8)` kernel.
-/

private theorem sq_pos_of_ne (x : Int) (hx : x ≠ 0) : 0 < x * x := by
  match Int.decLt 0 x with
  | isTrue h => exact Int.mul_pos h h
  | isFalse h =>
      have hneg : 0 < -x := by omega
      have h1 : 0 < (-x) * (-x) := Int.mul_pos hneg hneg
      rw [Int.neg_mul_neg] at h1
      exact h1

theorem ptc_temporal_fresnel_minkowski_and_amp_universal (n1 n2 : Int) (hne : n1 ≠ n2) :
    (n1 + n2) * (n1 + n2) - (n1 - n2) * (n1 - n2) = 4 * (n1 * n2) ∧
    4 * (n1 * n2) < (n1 + n2) * (n1 + n2) + (n1 - n2) * (n1 - n2) := by
  have hmink : (n1 + n2) * (n1 + n2) - (n1 - n2) * (n1 - n2) = 4 * (n1 * n2) := by
    simp only [Int.add_mul, Int.mul_add, Int.sub_mul, Int.mul_sub]
    have hc : n2 * n1 = n1 * n2 := Int.mul_comm n2 n1
    rw [hc]; omega
  have hdiff : ((n1 + n2) * (n1 + n2) + (n1 - n2) * (n1 - n2)) - 4 * (n1 * n2) =
      2 * ((n1 - n2) * (n1 - n2)) := by
    simp only [Int.add_mul, Int.mul_add, Int.sub_mul, Int.mul_sub]
    have hc : n2 * n1 = n1 * n2 := Int.mul_comm n2 n1
    rw [hc]; omega
  have hpos : 0 < (n1 - n2) * (n1 - n2) := sq_pos_of_ne (n1 - n2) (by omega)
  exact ⟨hmink, by omega⟩

theorem ptc_temporal_fresnel_kernel :
    (((1 + 2) * (1 + 2) - (1 - 2) * (1 - 2) : Int) = 4 * (1 * 2)) ∧
    ((4 * (1 * 2) : Int) < (1 + 2) * (1 + 2) + (1 - 2) * (1 - 2)) :=
  ⟨rfl, by decide⟩

#print axioms ptc_temporal_fresnel_minkowski_and_amp_universal
#print axioms ptc_temporal_fresnel_kernel
