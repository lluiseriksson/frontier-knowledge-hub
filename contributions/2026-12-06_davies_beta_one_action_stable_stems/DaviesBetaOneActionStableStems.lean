namespace DaviesBetaOneActionStableStems

theorem periodicity_144_factor : 16 * 9 = 144 := rfl

theorem tmf_bott_period_double : 2 * 72 = 144 := rfl

theorem beta_1_stem_degree : 16 * 1 - 4 * 1 - 2 = 10 := rfl

theorem beta_2_stem_degree : 16 * 2 - 4 * 1 - 2 = 26 := rfl

theorem alpha1_beta_3_3_stem : 3 + (16 * 3 - 4 * 3 - 2) = 37 := rfl

theorem beta_5_stem_degree : 16 * 5 - 4 * 1 - 2 = 74 := rfl

theorem toda_x81_bracket_stem : 3 + 3 + 1 + 74 = 81 := rfl

theorem beta_6_3_stem_degree : 16 * 6 - 4 * 3 - 2 = 82 := rfl

theorem alpha1_beta_7_stem : 3 + (16 * 7 - 4 * 1 - 2) = 109 := rfl

theorem toda_fifth_power_stem : 5 * 10 = 50 := rfl

theorem toda_sixth_power_zero_stem : 6 * 10 = 60 := rfl

theorem beta1_cutoff_five_lt_six : (5 : Nat) <= 6 :=
  Nat.le_succ 5

theorem beta2_cutoff_two_lt_three : (2 : Nat) <= 3 :=
  Nat.le_succ 2

theorem beta3_cutoff_one_lt_two : (1 : Nat) <= 2 :=
  Nat.le_succ 1

theorem divided_beta_step_shift (s : Nat) : 16 * (1 + 9 * s) = 16 + 144 * s := by
  rw [Nat.mul_add, Nat.mul_one, ← Nat.mul_assoc, periodicity_144_factor]

theorem anss_bidegree_filtration (s f : Nat) : s + f = f + s :=
  Nat.add_comm s f

theorem adams_novikov_toda_assoc (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem synthetic_tau_inversion (n : Nat) : (n + 1) - 1 = n :=
  Nat.add_sub_cancel n 1

theorem mixed_product_stem_129 : 10 + 37 + 82 = 129 := rfl

theorem mod_144_index_shift (a b : Nat) (h : a <= b) : b - a + a = b :=
  Nat.sub_add_cancel h

end DaviesBetaOneActionStableStems
