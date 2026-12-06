namespace MorrisPetersenTatumBpgl1Splittings

theorem motivic_stem_is_twice_weight (w : Nat) : w + w = 2 * w := by
  rw [<- Nat.two_mul]

theorem motivic_shift_half (w : Nat) : (w + w) - w = w := by
  exact Nat.add_sub_cancel w w

theorem legendre_denom_pos (p : Nat) : 2 <= p -> 1 <= p - 1 := by
  intro h
  exact Nat.le_sub_of_add_le h

theorem adams_cover_summand_count (nu : Nat) : 1 <= nu + 1 := by
  exact Nat.le_add_left 1 nu

theorem bpgl0_plus_bpgl1_split (nu : Nat) : (nu + 1) - 1 = nu := by
  exact Nat.add_sub_cancel nu 1

theorem smash_bidegree_stem_add (a b p : Nat) :
    2 * ((a + b) * p) = 2 * (a * p) + 2 * (b * p) := by
  rw [Nat.add_mul, Nat.mul_add]

theorem n_line_adams_index_add (m1 m2 : Nat) : m1 + m2 = m2 + m1 := by
  exact Nat.add_comm m1 m2

theorem n_line_adams_assoc (m1 m2 m3 : Nat) : (m1 + m2) + m3 = m1 + (m2 + m3) := by
  exact Nat.add_assoc m1 m2 m3

theorem margolis_xi_weight_shift (p : Nat) : 1 <= p -> (p - 1) + 1 = p := by
  intro h
  exact Nat.sub_add_cancel h

theorem effective_k_theory_p_two : 2 * (2 - 1) = 2 := by
  rfl

theorem cooperations_k2_stem : 2 * (2 * (2 - 1)) + 2 * (2 - 1) = 6 := by
  rfl

theorem cooperations_k2_weight : 2 * (2 - 1) + (2 - 1) = 3 := by
  rfl

theorem steenrod_subalgebra_ext_bound (s f : Nat) : s <= s + f := by
  exact Nat.le_add_right s f

theorem multinomial_carry_le (a b : Nat) : a <= b -> a + (b - a) = b := by
  intro h
  exact Nat.add_sub_cancel' h

theorem lightning_flash_ses_width (m : Nat) : m <= m + 1 := by
  exact Nat.le_add_right m 1

theorem tau_zeta_filtration_shift (r : Nat) : 1 <= r -> 1 <= r + 1 := by
  intro h
  exact Nat.le_trans h (Nat.le_add_right r 1)

theorem prime_power_step (p i : Nat) : p * (p ^ i) = p ^ (i + 1) := by
  rw [Nat.pow_succ, Nat.mul_comm]

theorem bidegree_mul_comm (a b : Nat) : a * b = b * a := by
  exact Nat.mul_comm a b

theorem adams_resolution_step_bound (k m : Nat) : k <= k * (m + 1) := by
  simpa [Nat.mul_one] using Nat.mul_le_mul_left k (Nat.le_add_left 1 m)

theorem zero_valuation_unit : 0 + 1 = 1 := by
  rfl

end MorrisPetersenTatumBpgl1Splittings
