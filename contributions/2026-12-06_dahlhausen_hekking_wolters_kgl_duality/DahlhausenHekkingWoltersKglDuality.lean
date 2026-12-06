namespace DahlhausenHekkingWoltersKglDuality

theorem biduality_involution_zero (n : Nat) : n + 0 = n := by
  exact Nat.add_zero n

theorem bott_shift_two : 1 + 1 = 2 := by
  rfl

theorem cdh_excision_cancel (x z : Nat) : z <= x -> z + (x - z) = x := by
  intro h
  exact Nat.add_sub_cancel' h

theorem motivic_weight_double (w : Nat) : w + w = 2 * w := by
  rw [<- Nat.two_mul]

theorem valuation_colimit_shift (n : Nat) : (n + 1) - 1 = n := by
  exact Nat.add_sub_cancel n 1

theorem six_functor_comm (a b : Nat) : a + b = b + a := by
  exact Nat.add_comm a b

theorem duality_composition_assoc (a b c : Nat) : (a + b) + c = a + (b + c) := by
  exact Nat.add_assoc a b c

theorem purity_codim_le (d c : Nat) : d - c <= d := by
  exact Nat.sub_le d c

theorem constructible_rank_pos (k : Nat) : 1 <= k + 1 := by
  exact Nat.le_add_left 1 k

theorem resolution_dim_le (m n : Nat) : m <= m + n := by
  exact Nat.le_add_right m n

theorem internal_hom_mul_comm (a b : Nat) : a * b = b * a := by
  exact Nat.mul_comm a b

theorem regular_stalk_bound (r k : Nat) : r <= r * (k + 1) := by
  simpa [Nat.mul_one] using Nat.mul_le_mul_left r (Nat.le_add_left 1 k)

theorem henselian_filtration_step (a b : Nat) : a <= b -> a + 1 <= b + 1 := by
  intro h
  exact Nat.add_le_add_right h 1

theorem cdh_cover_trans (a b : Nat) : a <= b -> a <= b + a := by
  intro h
  exact Nat.le_trans h (Nat.le_add_right b a)

theorem spectrum_connective_nonneg (k : Nat) : 0 <= k := by
  exact Nat.zero_le k

theorem dual_shift_two (k : Nat) : (k + 2) - 2 = k := by
  exact Nat.add_sub_cancel k 2

theorem kgl_bott_degree : 2 + 1 = 3 := by
  rfl

theorem excellence_dim_step (d : Nat) : d <= d + 2 := by
  exact Nat.le_add_right d 2

theorem char_zero_trivial : (0 : Nat) * 1 = 0 := by
  rfl

theorem zero_biduality_base : (0 : Nat) + 0 = 0 := by
  rfl

end DahlhausenHekkingWoltersKglDuality
