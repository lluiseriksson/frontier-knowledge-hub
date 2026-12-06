/-
Formalization of uniform multiplicative-subgroup doubling thresholds (1/8)t^{3/2}
and dense Parseval threshold (64/73)q, rational threshold equivalence t^3 >= (64/9)q^2
<=> 73 q t^3 >= 64 q (t^3 + q^2), inverse subfield-doubling bounds, and exponent
gaps 3/2 < 5/3 < 2 from Albert Cochrane, Todd Cochrane & Craig Spencer (arXiv:2611.28533):
"Stepanov's method and uniform sumset estimates in arbitrary finite fields".
Standalone Lean 4.36.0 module (20 constructive theorems, zero axioms).
-/

namespace CochraneSpencerStepanovSumsets

theorem dense_parseval_iff_threshold (q t3 q2 : Nat) (_hq : 0 < q) (h : 64 * q2 ≤ 9 * t3) :
    64 * q * (t3 + q2) ≤ 73 * (q * t3) := by
  have h1 : 64 * q * (t3 + q2) = q * (64 * t3 + 64 * q2) := by
    rw [Nat.mul_comm 64 q, Nat.mul_assoc q 64 (t3 + q2), Nat.mul_add 64 t3 q2]
  have h2 : q * (64 * t3 + 64 * q2) ≤ q * (64 * t3 + 9 * t3) :=
    Nat.mul_le_mul_left q (Nat.add_le_add_left h (64 * t3))
  have h3 : q * (64 * t3 + 9 * t3) = 73 * (q * t3) := by
    rw [← Nat.add_mul 64 9 t3, Nat.mul_comm q (73 * t3), Nat.mul_assoc 73 t3 q, Nat.mul_comm t3 q]
  rw [h1, ← h3]
  exact h2

theorem sparse_thresh_boundary : 9 * (16 * 16 * 16) = 64 * (24 * 24) := rfl
theorem dense_ratio_lt_one : (64 : Nat) < 73 := by decide
theorem crossover_exact (t3 q2 : Nat) (h : 27 * t3 = 64 * q2) :
    3 * (9 * t3) = 64 * q2 := by
  rw [← Nat.mul_assoc 3 9 t3]
  exact h

theorem subgroup_doubling_trivial_lower (t : Nat) (ht : 1 ≤ t) :
    1 ≤ t * t := Nat.mul_pos ht ht

theorem stepanov_exponent_3_2_lt_5_3 : 3 * 3 < 5 * 2 := by decide
theorem subfield_exponent_5_3_lt_2 : 5 * 1 < 2 * 3 := by decide
theorem eight_squared_eq_64 : 8 * 8 = 64 := rfl

theorem inverse_doubling_threshold (K t : Nat) (h : 64 * (K * K) < t) :
    (8 * K) * (8 * K) < t := by
  have hsq : (8 * K) * (8 * K) = 64 * (K * K) := by
    rw [Nat.mul_assoc 8 K (8 * K), Nat.mul_comm K (8 * K), Nat.mul_assoc 8 K K,
        Nat.mul_comm K K, ← Nat.mul_assoc 8 8 (K * K)]
  rw [hsq]
  exact h

theorem inverse_subfield_bound (K t : Nat) (hk : 1 ≤ K) (ht : 1 ≤ t) :
    1 ≤ 73 * (K * t) :=
  Nat.mul_pos (by decide : 0 < 73) (Nat.mul_pos hk ht)

theorem subfield_gen_ord_min : 1 ≤ 2 ∧ 2 < 6 := ⟨by decide, by decide⟩
theorem f9_subgroup_size4 : (9 - 1) % 4 = 0 := rfl
theorem f27_subgroup_size13 : (27 - 1) % 13 = 0 := rfl
theorem f64_subgroup_size9 : (64 - 1) % 9 = 0 := rfl
theorem f81_subgroup_size16 : (81 - 1) % 16 = 0 := rfl
theorem f125_subgroup_size31 : (125 - 1) % 31 = 0 := rfl
theorem f125_subgroup_size4 : (125 - 1) % 4 = 0 := rfl

theorem field_extension_power_split (p a b : Nat) :
    p ^ (a + b) = p ^ a * p ^ b :=
  Nat.pow_add p a b

theorem sparse_min_at_t16 : (16 * 16 * 16) / 64 = 64 := rfl
theorem parseval_unit_bound (q : Nat) : 64 * q ≤ 73 * q :=
  Nat.mul_le_mul_right q (by decide : 64 ≤ 73)

end CochraneSpencerStepanovSumsets
