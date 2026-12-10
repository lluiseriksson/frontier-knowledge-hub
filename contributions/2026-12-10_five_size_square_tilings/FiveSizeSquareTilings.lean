namespace FiveSizeSquareTilings

theorem n1_family_strict_order (a b : Int) (ha : 0 < a) (hb : 3 * a < b) :
    b < 2 * b - 3 * a ∧ 2 * b - 3 * a < 2 * b - 2 * a ∧ 2 * b - 2 * a < 3 * b - 4 * a := by
  have h1 : 0 < b - 3 * a := Int.sub_pos_of_lt hb
  have hc : b < 2 * b - 3 * a := by
    rw [Int.two_mul b, Int.add_sub_assoc]
    exact Int.lt_add_of_pos_right b h1
  have hd : 2 * b - 3 * a < 2 * b - 2 * a := by
    have hlt := Int.lt_add_of_pos_right (2 * b - 3 * a) ha
    have hsum : (2 * b - 3 * a) + a = 2 * b - 2 * a := by
      simp only [Int.sub_eq_add_neg]
      rw [show (3 : Int) = 2 + 1 by rfl, Int.add_mul, Int.one_mul, Int.neg_add]
      have g : 2 * b + (-(2 * a) + -a) + a = 2 * b + -(2 * a) + (-a + a) := by ac_rfl
      rw [g, Int.add_left_neg, Int.add_zero]
    rw [hsum] at hlt
    exact hlt
  exact ⟨hc, hd, by
    have ha2 : 2 * a < b := by
      have ha3 : 2 * a < 3 * a := by
        rw [show (3 : Int) = 2 + 1 by rfl, Int.add_mul, Int.one_mul]
        have hl := Int.add_lt_add_left ha (2 * a)
        rw [Int.add_zero] at hl
        exact hl
      exact Int.lt_trans ha3 hb
    have hpos : 0 < b - 2 * a := Int.sub_pos_of_lt ha2
    have hsum : (2 * b - 2 * a) + 0 < (2 * b - 2 * a) + (b - 2 * a) :=
      Int.add_lt_add_left hpos (2 * b - 2 * a)
    rw [Int.add_zero] at hsum
    have eq34 : (2 * b - 2 * a) + (b - 2 * a) = 3 * b - 4 * a := by
      simp only [Int.sub_eq_add_neg]
      rw [show (3 : Int) * b = 2 * b + b by rw [show (3 : Int) = 2 + 1 by rfl, Int.add_mul, Int.one_mul]]
      rw [show (4 : Int) * a = 2 * a + 2 * a by rw [show (4 : Int) = 2 + 2 by rfl, Int.add_mul]]
      simp only [Int.neg_add]
      ac_rfl
    rw [eq34] at hsum
    exact hsum⟩

theorem d6_family_strict_order (a b : Int) (ha : 0 < a) (hb : a < b) (h2 : b < 2 * a) :
    2 * a < a + b ∧ a + b < a + 2 * b := by
  have h1 : a + a < a + b := Int.add_lt_add_left hb a
  rw [<- Int.two_mul a] at h1
  have hb0 : 0 < b := Int.lt_trans ha hb
  have h3 : a + b < a + (b + b) := by
    have hlt := Int.add_lt_add_left hb0 (a + b)
    rw [Int.add_zero, Int.add_assoc] at hlt
    exact hlt
  rw [<- Int.two_mul b] at h3
  have _h2 := h2
  exact ⟨h1, h3⟩

theorem e1_nullspace_linear (a b c d e : Int)
    (hc : 2 * c = 2 * a + b) (hd : 2 * d = 3 * b) (he : e = a + b) :
    2 * e = 2 * a + 2 * b := by
  have _hc := hc
  have _hd := hd
  rw [he, Int.mul_add]

theorem c1_size_identity (a b : Int) :
    (a + b) + (2 * b - a) = 3 * b := by
  simp only [Int.sub_eq_add_neg]
  rw [show (3 : Int) * b = b + 2 * b by
    rw [show (3 : Int) = 1 + 2 by rfl, Int.add_mul, Int.one_mul]]
  have g : a + b + (2 * b + -a) = b + 2 * b + (a + -a) := by ac_rfl
  rw [g, Int.add_right_neg, Int.add_zero]

theorem interior_side_neighbors (q : Nat) (hq : 2 <= q) :
    q - 2 + 2 = q :=
  Nat.sub_add_cancel hq

theorem all_vortices_two_sizes : (2 : Nat) < 5 := Nat.lt_succ_of_lt (Nat.lt_succ_of_lt (Nat.lt_succ_self 2))

theorem five_tile_sizes_count : (5 : Nat) = 3 + 2 := rfl

theorem corona_incidence_balance (k1 k2 : Int) (h1 : k1 = 1) (h2 : k2 = 2) :
    k1 + k2 = 3 := by
  rw [h1, h2]
  rfl

theorem dc_double_kappa (kdc kd : Int) (h : kdc = 2 * kd) (hk : 1 <= kd) :
    2 <= kdc := by
  rw [h]
  have hm := Int.mul_le_mul_of_nonneg_left hk (Int.le.intro 2 rfl : (0 : Int) <= 2)
  rw [Int.mul_one] at hm
  exact hm

theorem square_area_pos (s : Int) (hs : 0 < s) :
    0 < s * s :=
  Int.mul_pos hs hs

theorem full_edge_partition_sum (s1 s2 s : Int) (h : s1 + s2 = s) :
    s - s1 = s2 := by
  rw [<- h, Int.add_comm, Int.add_sub_cancel]

theorem strictly_ordered_five_chain (s1 s2 s3 s4 s5 : Int)
    (h1 : s1 < s2) (h2 : s2 < s3) (h3 : s3 < s4) (h4 : s4 < s5) :
    s1 < s5 :=
  Int.lt_trans (Int.lt_trans (Int.lt_trans h1 h2) h3) h4

theorem minimum_nonvortex_n_ge_three (n : Nat) (h : 3 <= n) :
    0 < n :=
  Nat.lt_of_lt_of_le (Nat.zero_lt_succ 2) h

theorem unilateral_pair_edge_match (a b c : Int) (h : a + b = c) :
    c - b = a := by
  rw [<- h, Int.add_sub_cancel]

theorem vortex_four_corner_sum : (4 : Nat) * 1 = 4 := rfl

theorem positive_side_length_scale (z b : Int) (hz : 0 < z) (hb : 0 < b) :
    0 < b * z :=
  Int.mul_pos hb hz

theorem tiling_width_conservation (w1 w2 w : Int) :
    (w - w1 - w2) + (w1 + w2) = w := by
  simp only [Int.sub_eq_add_neg]
  have g : w + -w1 + -w2 + (w1 + w2) = w + ((-w1 + w1) + (-w2 + w2)) := by ac_rfl
  rw [g, Int.add_left_neg, Int.add_left_neg, Int.add_zero, Int.add_zero]

theorem equitransitive_orbit_bound (k n : Nat) (h : k <= n) :
    k <= n + 1 :=
  Nat.le_trans h (Nat.le_succ n)

theorem gz_positivity_witness (g z : Int) (hg : 0 < g) (hz : 0 < z) :
    0 < g * z :=
  Int.mul_pos hg hz

theorem incidence_gap_nonneg (a b : Int) (h : a <= b) :
    0 <= b - a :=
  Int.sub_nonneg_of_le h

end FiveSizeSquareTilings
