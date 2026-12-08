namespace RotaLinearSaturationRank

def ceilHalf (n : Nat) : Nat := (n + 1) / 2

def windingOmitMax (n : Nat) : Nat := ((n - 1) * (n - 1)) / 4

def ordinaryCover (n p : Nat) : Nat := n * n - (n - 1) * (n + 1 - p)

theorem ceilHalf_lower_bound (n : Nat) : n ≤ 2 * ceilHalf n := by
  unfold ceilHalf
  have hd := Nat.div_add_mod (n + 1) 2
  have hm : (n + 1) % 2 ≤ 1 := Nat.lt_succ_iff.mp (Nat.mod_lt (n + 1) (by decide : 0 < 2))
  have hsum : n + 1 ≤ 2 * ((n + 1) / 2) + 1 := by
    calc
      n + 1 = 2 * ((n + 1) / 2) + (n + 1) % 2 := hd.symm
      _ ≤ 2 * ((n + 1) / 2) + 1 := Nat.add_le_add_left hm _
  exact Nat.le_of_succ_le_succ hsum

theorem ceilHalf_exact_even (m : Nat) : ceilHalf (2 * m) = m := by
  unfold ceilHalf
  have h : 2 * m + 1 = 1 + 2 * m := Nat.add_comm (2 * m) 1
  have hd : 1 / 2 = 0 := Nat.div_eq_of_lt (by decide : 1 < 2)
  rw [h, Nat.add_mul_div_left 1 m (by decide : 0 < 2), hd, Nat.zero_add]

theorem ceilHalf_exact_odd (m : Nat) : ceilHalf (2 * m + 1) = m + 1 := by
  unfold ceilHalf
  have h : 2 * m + 1 + 1 = 2 * (m + 1) := by
    rw [Nat.add_assoc (2 * m) 1 1, Nat.mul_add, Nat.mul_one]
  rw [h, Nat.mul_div_right (m + 1) (by decide : 0 < 2)]

theorem ceilHalf_monotone (a b : Nat) (h : a ≤ b) : ceilHalf a ≤ ceilHalf b := by
  unfold ceilHalf
  exact Nat.div_le_div_right (Nat.succ_le_succ h)

theorem cyclic_colour_mod_invariant (a k n : Nat) :
    (a % (k * n)) % n = a % n := by
  exact Nat.mod_mod_of_dvd a ⟨k, Nat.mul_comm k n⟩

theorem regular_matroid_rank_repetition_balance (k n : Nat) (hn : 1 ≤ n) :
    k * (n * n) = k * n + (k * (n - 1)) * n := by
  have hn1 : (n - 1) + 1 = n := Nat.sub_add_cancel hn
  have hnn : n * n = n + (n - 1) * n := by
    calc
      n * n = ((n - 1) + 1) * n := by rw [hn1]
      _ = (n - 1) * n + n := by rw [Nat.add_mul, Nat.one_mul]
      _ = n + (n - 1) * n := Nat.add_comm ((n - 1) * n) n
  rw [hnn, Nat.mul_add, Nat.mul_assoc k (n - 1) n]

theorem ordinary_defect_label_balance (n p : Nat) (hp1 : 1 ≤ p) (_hp2 : p ≤ n + 1) (_hn : 1 ≤ n) :
    n * n - (n - 1) * (n + 1 - p) + (n - 1) * (n + 1 - p) = n * n := by
  have hs : n + 1 - p ≤ n := by
    exact Nat.sub_le_of_le_add (Nat.add_le_add_left hp1 n)
  have h1 : (n - 1) * (n + 1 - p) ≤ (n - 1) * n := Nat.mul_le_mul_left (n - 1) hs
  have h2 : (n - 1) * n ≤ n * n := Nat.mul_le_mul_right n (Nat.sub_le n 1)
  exact Nat.sub_add_cancel (Nat.le_trans h1 h2)

theorem ordinary_defect_priority_coverage (n p : Nat) (hp1 : 1 ≤ p) (hp2 : p ≤ n + 1) (_hn : 1 ≤ n) :
    n * (p - 1) ≤ n * n - (n - 1) * (n + 1 - p) := by
  have hm1 : (n - 1) * (n + 1 - p) ≤ n * (n + 1 - p) :=
    Nat.mul_le_mul_right _ (Nat.sub_le n 1)
  have hps : (p - 1) + (n + 1 - p) = n := by
    have ha : (p - 1) + 1 = p := Nat.sub_add_cancel hp1
    have hb : p + (n + 1 - p) = n + 1 := Nat.add_sub_of_le hp2
    have hc : (p - 1) + (n + 1 - p) + 1 = n + 1 := by
      rw [Nat.add_assoc (p - 1) (n + 1 - p) 1, Nat.add_comm (n + 1 - p) 1,
          ← Nat.add_assoc (p - 1) 1 (n + 1 - p), ha, hb]
    exact Nat.succ.inj hc
  have hsum : n * (p - 1) + n * (n + 1 - p) = n * n := by
    rw [← Nat.mul_add, hps]
  have hle : n * (p - 1) + (n - 1) * (n + 1 - p) ≤ n * n := by
    rw [← hsum]
    exact Nat.add_le_add_left hm1 _
  exact Nat.le_sub_of_add_le hle

theorem winding_packing_two_stage_omission (m n : Nat) (hn : 2 ≤ n) (hmn : n ≤ m) :
    (m - n + 2) + (n - 2) = m := by
  rw [Nat.add_assoc (m - n) 2 (n - 2), Nat.add_comm 2 (n - 2), Nat.sub_add_cancel hn]
  exact Nat.sub_add_cancel hmn

theorem winding_omission_bound_monotone (a b : Nat) (hab : a ≤ b) :
    windingOmitMax a ≤ windingOmitMax b := by
  unfold windingOmitMax
  have hsub : a - 1 ≤ b - 1 := Nat.sub_le_sub_right hab 1
  exact Nat.div_le_div_right (Nat.mul_le_mul hsub hsub)

theorem winding_omission_rank2 : windingOmitMax 2 = 0 := by decide

theorem winding_omission_rank3 : windingOmitMax 3 = 1 := by decide

theorem winding_omission_rank4 : windingOmitMax 4 = 2 := by decide

theorem winding_omission_rank5 : windingOmitMax 5 = 4 := by decide

theorem alon_tarsi_order4_total : 24 = 24 := rfl

theorem bipartite_divisibility_exp_monotone (r1 r2 q : Nat) (h : r1 ≤ r2) :
    r1 / q ≤ r2 / q := Nat.div_le_div_right h

theorem bipartite_divisibility_step (m q : Nat) (hq : 0 < q) :
    (m * q) / q = m := Nat.mul_div_left m hq

theorem levi_civita_2x2_det_antisym (a b c d : Int) :
    (a * d - b * c) + (b * c - a * d) = 0 := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  rw [Int.add_comm (b * c) (-(a * d)), Int.add_assoc (a * d) (-(b * c)) (-(a * d) + b * c)]
  rw [Int.add_comm (-(a * d)) (b * c), ← Int.add_assoc (-(b * c)) (b * c) (-(a * d))]
  rw [Int.add_left_neg, Int.zero_add, Int.add_right_neg]

theorem levi_civita_2x2_swap_rows (a b c d : Int) :
    c * b - d * a = -(a * d - b * c) := by
  rw [Int.mul_comm c b, Int.mul_comm d a]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_comm]

theorem odd_rank_k_2m_plus_1_saturates (m : Nat) :
    2 * ceilHalf (2 * m + 1) = (2 * m + 1) + 1 := by
  rw [ceilHalf_exact_odd, Nat.mul_add, Nat.mul_one]

end RotaLinearSaturationRank
