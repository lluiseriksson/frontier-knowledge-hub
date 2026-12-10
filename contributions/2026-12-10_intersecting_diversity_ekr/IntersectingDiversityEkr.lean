namespace IntersectingDiversityEkr

theorem three_core_pigeonhole_intersect (a b c : Nat)
    (ha : 2 <= a) (hb : 2 <= b) (hc : a + b <= 3 + c) :
    1 <= c := by
  have h4 : 4 <= a + b := Nat.add_le_add ha hb
  have h3c : 4 <= 3 + c := Nat.le_trans h4 hc
  have hs := Nat.sub_le_sub_right h3c 3
  rw [Nat.add_comm 3 c, Nat.add_sub_cancel] at hs
  exact hs

theorem diversity_n_ge_4k_pos (k n : Nat) (hk : 2 <= k) (hn : 4 * k <= n) :
    8 <= n :=
  Nat.le_trans (by
    calc
      8 = 4 * 2 := rfl
      _ <= 4 * k := Nat.mul_le_mul_left 4 hk) hn

theorem diversity_degree_remainder (tot maxDeg : Int) (h : maxDeg <= tot) :
    0 <= tot - maxDeg :=
  Int.sub_nonneg_of_le h

theorem lt_norm_ratio_nonneg (t : Int) (ht : 2 <= t) :
    0 < t * (t - 1) :=
  Int.mul_pos (Int.lt_of_lt_of_le (Int.le.intro 1 rfl) ht)
    (Int.lt_of_lt_of_le (Int.le.intro 0 rfl) (Int.sub_le_sub_right ht 1))

theorem wh_minus_wl_nonneg (x : Int) (h1 : 1 <= 3 * x) (h2 : x <= 2) :
    0 <= (3 * x - 1) * (2 - x) :=
  Int.mul_nonneg (Int.sub_nonneg_of_le h1) (Int.sub_nonneg_of_le h2)

theorem u_rational_num_nonneg (x : Int) (hx0 : 0 <= x) (hx1 : x <= 2) :
    0 <= x * (8 - 3 * x) := by
  have hx3 : 3 * x <= 6 := Int.mul_le_mul_of_nonneg_left hx1 (Int.le.intro 3 rfl)
  exact Int.mul_nonneg hx0 (Int.sub_nonneg_of_le (Int.le_trans hx3 (Int.le.intro 2 rfl)))

theorem ekr_k3_n12_diversity : (12 : Nat) - 3 = 9 := rfl

theorem ekr_k3_n12_bound : (11 : Nat) * 10 / 2 = 55 := rfl

theorem star_family_cap_le_ekr (g ekr : Int) (h : g <= ekr) :
    g + 0 <= ekr := by
  rw [Int.add_zero]
  exact h

theorem uniformity_k_ge_two (k : Nat) (hk : 2 <= k) :
    (k - 2) + 2 = k :=
  Nat.sub_add_cancel hk

theorem threshold_6000_pos : (0 : Nat) < 6000 := Nat.zero_lt_succ 5999

theorem denominator_n_minus_1_2 (n : Int) (hn : 4 <= n) :
    0 < (n - 1) * (n - 2) :=
  Int.mul_pos (Int.lt_of_lt_of_le (Int.le.intro 2 rfl) (Int.sub_le_sub_right hn 1))
    (Int.lt_of_lt_of_le (Int.le.intro 1 rfl) (Int.sub_le_sub_right hn 2))

theorem pairwise_degree_diff (d1 d2 : Int) (h : d1 <= d2) :
    0 <= d2 - d1 :=
  Int.sub_nonneg_of_le h

theorem deletion_weight_nonneg (v : Int) (hv : v <= 1) :
    0 <= 1 - v :=
  Int.sub_nonneg_of_le hv

theorem three_element_core_size : (1 : Nat) + 1 + 1 = 3 := rfl

theorem symmetric_intersection_comm (a b : Nat) :
    a + b = b + a :=
  Nat.add_comm a b

theorem diversity_monotone_subset (g1 g2 : Int) (h : g1 <= g2) :
    g1 + 1 <= g2 + 1 :=
  Int.add_le_add_right h 1

theorem four_k_exceeds_two_k (k : Int) (hk : 0 <= k) :
    2 * k <= 4 * k :=
  Int.mul_le_mul_of_nonneg_right (Int.le.intro 2 rfl) hk

theorem trivial_disjoint_zero : (0 : Nat) * 9 = 0 := rfl

theorem unity_complement_two : (2 : Int) - 1 = 1 := rfl

end IntersectingDiversityEkr
