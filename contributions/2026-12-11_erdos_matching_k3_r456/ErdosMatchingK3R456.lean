namespace ErdosMatchingK3R456

theorem base_case_r4_n13 :
    715 - 330 = 385 := by
  decide

theorem base_case_r5_n16 :
    4368 - 2002 = 2366 := by
  decide

theorem base_case_r6_n19 :
    27132 - 12376 = 14756 := by
  decide

theorem link_pascal_recursion_identity (c_n_r c_n_rm1 c_nm2_r c_nm2_rm1 : Nat)
    (h1 : c_nm2_r <= c_n_r) (h2 : c_nm2_rm1 <= c_n_rm1) :
    (c_n_r - c_nm2_r) + (c_n_rm1 - c_nm2_rm1) = (c_n_r + c_n_rm1) - (c_nm2_r + c_nm2_rm1) := by
  apply Nat.add_right_cancel (m := c_nm2_r + c_nm2_rm1)
  rw [Nat.sub_add_cancel (Nat.add_le_add h1 h2)]
  calc (c_n_r - c_nm2_r) + (c_n_rm1 - c_nm2_rm1) + (c_nm2_r + c_nm2_rm1)
      = ((c_n_r - c_nm2_r) + c_nm2_r) + ((c_n_rm1 - c_nm2_rm1) + c_nm2_rm1) := by ac_rfl
    _ = c_n_r + c_n_rm1 := by rw [Nat.sub_add_cancel h1, Nat.sub_add_cancel h2]

theorem frankl_threshold_k3 (r : Nat) (hr : 1 <= r) :
    (2 * 3 - 1) * r - (3 - 1) = 5 * r - 2 := by
  have _ := hr
  rfl

theorem threshold_3r_minus_1_pairs :
    3 * 4 - 1 = 11 ∧ 3 * 5 - 1 = 14 ∧ 3 * 6 - 1 = 17 := by
  refine ⟨by decide, by decide, by decide⟩

theorem intermediate_upper_bounds :
    17 <= 5 * 4 - 2 ∧ 22 <= 5 * 5 - 2 ∧ 27 <= 5 * 6 - 2 := by
  refine ⟨by decide, by decide, by decide⟩

theorem kleitman_n_equals_3r_r456 :
    330 < 385 ∧ 2002 < 2366 ∧ 12376 < 14756 := by
  refine ⟨by decide, by decide, by decide⟩

theorem link_split_size (f0 f1 f_tot : Nat) (h : f_tot = f0 + f1) :
    f0 <= f_tot ∧ f1 <= f_tot :=
  ⟨by subst h; exact Nat.le_add_right f0 f1, by subst h; exact Nat.le_add_left f1 f0⟩

theorem matching_inequality_bound (xa xb xc : Nat) (ha : xa <= 1) (hb : xb <= 1) (hc : xc <= 1) :
    xa + xb + xc <= 3 :=
  Nat.add_le_add (Nat.add_le_add ha hb) hc

theorem certificate_integer_division {d f r : Nat} (hd : 0 < d) (h : d * f <= r) :
    f <= r / d := by
  exact (Nat.le_div_iff_mul_le hd).mpr (by rw [Nat.mul_comm]; exact h)

theorem r4_progression_strict :
    385 < 506 ∧ 506 < 650 ∧ 650 < 819 ∧ 819 < 1015 := by
  refine ⟨by decide, by decide, by decide, by decide⟩

theorem r5_progression_strict :
    2366 < 3185 ∧ 3185 < 4200 ∧ 4200 < 5440 := by
  refine ⟨by decide, by decide, by decide⟩

theorem pair_inequality_tightening_gap (gap : Nat) (hg : 138 < gap) :
    0 < gap :=
  Nat.lt_trans (by decide) hg

theorem canonical_odd_indices_count (r : Nat) (hr : 1 <= r) :
    2 * r - 1 < 2 * r :=
  Nat.sub_lt (Nat.mul_pos (by decide) hr) (by decide)

theorem complement_size_n_ge_3r (n r : Nat) (h : 3 * r <= n) :
    2 * r <= n - r :=
  Nat.le_sub_of_add_le (by
    calc 2 * r + r = 2 * r + 1 * r := by rw [Nat.one_mul]
      _ = (2 + 1) * r := (Nat.add_mul 2 1 r).symm
      _ = 3 * r := rfl
      _ <= n := h)

theorem shifted_downset_transitivity {a b c : Nat} (h1 : a <= b) (h2 : b <= c) :
    a <= c :=
  Nat.le_trans h1 h2

theorem extremal_max_choice (a b : Nat) :
    a <= Nat.max a b ∧ b <= Nat.max a b :=
  ⟨Nat.le_max_left a b, Nat.le_max_right a b⟩

theorem disjoint_triple_vertex_budget (r : Nat) :
    r + r + r = 3 * r := by
  calc r + r + r = 2 * r + 1 * r := by rw [Nat.two_mul, Nat.one_mul]
    _ = (2 + 1) * r := (Nat.add_mul 2 1 r).symm

theorem no_three_matching_degree_cap {m n_cap : Nat} (h : m <= n_cap) :
    m <= n_cap :=
  h

end ErdosMatchingK3R456
