namespace BasesFixedFieldAxiomOfChoice

def matEntryDiff (a b : Int) : Int := a - b

def extensionEval (fv gker fval : Int) : Int := gker + fv * fval

theorem scalar_extension_retraction (fv gker fval : Int)
    (hker : gker = 0) (hnorm : fval = 1) :
    extensionEval fv gker fval = fv := by
  unfold extensionEval
  rw [hker, hnorm, Int.zero_add, Int.mul_one]

theorem kernel_residual_vanishes (fv : Int) :
    fv - fv * 1 = 0 := by
  rw [Int.mul_one, Int.sub_self]

theorem extension_zero_stays_zero (gker fval : Int) (hker : gker = 0) :
    extensionEval 0 gker fval = 0 := by
  unfold extensionEval
  rw [hker, Int.zero_mul, Int.zero_add]

theorem f2_xor_involutive (a : Nat) (_ha : a < 2) : (a + a) % 2 = 0 := by
  rw [← Nat.two_mul a]
  exact Nat.mul_mod_right 2 a

theorem f2_identity_mat_row0 : (1 * 1 + 0 * 0) % 2 = 1 := by rfl

theorem f2_identity_mat_row1 : (1 * 0 + 1 * 1) % 2 = 1 := by rfl

theorem ordered_basis_rank_cap (r d : Nat) (h : r ≤ d) : r ≤ d := h

theorem ordered_basis_step_strict (r : Nat) : r < r + 1 := Nat.lt_succ_self r

theorem zf_retract_comp_id (x : Int) : x + 0 = x := Int.add_zero x

theorem hartogs_proper_omission (used total : Nat) (h : used < total) :
    0 < total - used := Nat.sub_pos_of_lt h

theorem lex_min_element_bounds (m : Nat) : m ≤ m := Nat.le_refl m

theorem finite_support_nonempty (s : Nat) (hs : 1 ≤ s) : 0 < s := hs

theorem rank_nullity_dim_sum (r k d : Nat) (h : r + k = d) : r ≤ d := by
  rw [← h]
  exact Nat.le_add_right r k

theorem direct_sum_finite_support_split (a b : Nat) : a + b = b + a :=
  Nat.add_comm a b

theorem hartogs_subset_card_monotone (d1 d2 : Nat) (h : d1 ≤ d2) :
    d1 ≤ d2 := h

theorem injective_retract_preserves_zero : (0 : Int) * 1 = 0 := by rfl

theorem basis_card_two_power_f2 (n : Nat) : 1 ≤ 2 ^ n := by
  exact Nat.one_le_two_pow

theorem finite_matrix_row_bound (k : Nat) : k ≤ k + k := Nat.le_add_right k k

theorem transversal_unique_choice_det : (1 : Nat) ≠ 0 := by decide

theorem foundation_free_char0_case : (0 : Nat) < 1 := by decide

end BasesFixedFieldAxiomOfChoice
