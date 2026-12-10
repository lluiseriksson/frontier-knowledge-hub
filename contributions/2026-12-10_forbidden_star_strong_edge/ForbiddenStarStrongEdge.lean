namespace ForbiddenStarStrongEdge

theorem erdos_nesetril_even_formula (k : Int) :
    5 * ((2 * k) * (2 * k)) = 4 * (5 * k * k) := by
  ac_rfl

theorem erdos_nesetril_odd_formula (k : Int) :
    5 * ((2 * k + 1) * (2 * k + 1)) - 2 * (2 * k + 1) + 1 =
      4 * (5 * k * k + 4 * k + 1) := by
  have e1 : (2 * k + 1) * (2 * k + 1) = 4 * k * k + 4 * k + 1 := by
    simp only [Int.add_mul, Int.mul_add, Int.one_mul, Int.mul_one]
    have c1 : 2 * k * (2 * k) = 4 * k * k := by ac_rfl
    have c2 : 2 * k + 2 * k = 4 * k := by
      rw [← Int.add_mul]
      rfl
    rw [c1, Int.add_assoc, ← Int.add_assoc (2 * k) (2 * k) 1, c2]
    ac_rfl
  rw [e1]
  simp only [Int.mul_add, Int.mul_one, Int.sub_eq_add_neg, Int.neg_add]
  have m1 : 5 * (4 * k * k) = 20 * k * k := by ac_rfl
  have m2 : 5 * (4 * k) = 20 * k := by ac_rfl
  have m3 : 2 * (2 * k) = 4 * k := by ac_rfl
  have m4 : 4 * (5 * k * k) = 20 * k * k := by ac_rfl
  have m5 : 4 * (4 * k) = 16 * k := by ac_rfl
  rw [m1, m2, m3, m4, m5]
  have hk : 20 * k = 16 * k + 4 * k := by
    rw [← Int.add_mul]
    rfl
  have e2 : (20 * k * k + 20 * k + 5) + (-(4 * k) + -2) + 1 =
      (20 * k * k + 16 * k) + (4 * k + -(4 * k)) + (5 + -2 + 1) := by
    rw [hk]
    ac_rfl
  rw [e2, Int.add_right_neg, Int.add_zero]
  rw [show (5 : Int) + -2 + 1 = 4 from rfl]

theorem claw_free_coarse_below_en (d : Int) :
    24 * (d * d) + 5 <= 25 * (d * d) + 5 := by
  have hsq : 0 <= d * d := by
    match Int.le_total 0 d with
    | Or.inl h => exact Int.mul_nonneg h h
    | Or.inr h =>
      have hn : 0 <= -d := by
        have ht := Int.add_le_add_right h (-d)
        rw [Int.zero_add, Int.add_right_neg] at ht
        exact ht
      have hs : (-d) * (-d) = d * d := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
      rw [← hs]
      exact Int.mul_nonneg hn hn
  have hm := Int.mul_le_mul_of_nonneg_right (Int.le.intro 1 rfl : (24 : Int) <= 25) hsq
  exact Int.add_le_add_right hm 5

theorem star_const_ordering_en_c4 : (5 : Int) * 18 < 25 * 4 :=
  Int.le.intro 9 rfl

theorem star_const_ordering_c4_c5 : (25 : Int) * 32 < 49 * 18 :=
  Int.le.intro 81 rfl

theorem clique_load_gap_identity (d q : Int) :
    (d * (d + 1) - (2 * q * d - q * (q - 1))) = (d - q) * (d - q + 1) := by
  have hL : d * (d + 1) - (2 * q * d - q * (q - 1)) =
      d * d + d + q * q + -q + -(2 * d * q) := by
    simp only [Int.sub_eq_add_neg, Int.mul_add, Int.mul_neg, Int.mul_one, Int.neg_add, Int.neg_neg]
    have e : 2 * q * d = 2 * d * q := by ac_rfl
    rw [e]
    ac_rfl
  have hR : (d - q) * (d - q + 1) =
      d * d + d + q * q + -q + -(2 * d * q) := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.mul_one]
    simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    have e : q * d = d * q := Int.mul_comm q d
    have e2 : -(d * q) + -(d * q) = -(2 * d * q) := by
      rw [← Int.neg_add, ← Int.two_mul]
      ac_rfl
    rw [e]
    have e3 : (d * d + -(d * q) + (-(d * q) + q * q)) + (d + -q) =
        d * d + d + q * q + -q + (-(d * q) + -(d * q)) := by ac_rfl
    rw [e3, e2]
  rw [hL, hR]

theorem consecutive_int_prod_nonneg (n : Int) :
    0 <= n * (n + 1) := by
  match n with
  | Int.ofNat m =>
    have hm : (0 : Int) <= Int.ofNat m := Int.natCast_nonneg m
    have hm1 : (0 : Int) <= Int.ofNat m + 1 := Int.add_nonneg hm (Int.le.intro 1 rfl)
    exact Int.mul_nonneg hm hm1
  | Int.negSucc 0 =>
    exact Int.le_refl 0
  | Int.negSucc (Nat.succ k) =>
    change 0 <= (-(Int.ofNat (k + 2))) * (-(Int.ofNat (k + 1)))
    rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    exact Int.mul_nonneg (Int.natCast_nonneg (k + 2)) (Int.natCast_nonneg (k + 1))

theorem clique_load_universal_bound (d q : Int) :
    2 * q * d - q * (q - 1) <= d * (d + 1) := by
  have h := consecutive_int_prod_nonneg (d - q)
  rw [← clique_load_gap_identity d q] at h
  have ha := Int.add_le_add_right h (2 * q * d - q * (q - 1))
  rw [Int.zero_add, Int.sub_add_cancel] at ha
  exact ha

theorem conflict_graph_chromatic_sandwich (w x chi chix : Int)
    (h1 : w <= x) (h2 : x <= chi) (h3 : chi <= chix) :
    w <= chix :=
  Int.le_trans (Int.le_trans h1 h2) h3

theorem strong_chromatic_le_list (chi chis : Int) (h : chi <= chis) :
    0 <= chis - chi :=
  Int.sub_nonneg_of_le h

theorem linear_hypergraph_rank_bound (degSum binomQ : Int) (h : binomQ <= degSum) :
    0 <= degSum - binomQ :=
  Int.sub_nonneg_of_le h

theorem degeneracy_implies_list_coloring (d listChi : Int) (h : listChi <= d + 1) :
    0 <= d + 1 - listChi :=
  Int.sub_nonneg_of_le h

theorem star_free_neighborhood_matching (deg nStar : Int) (h : 0 <= deg) (hs : 0 <= nStar) :
    0 <= deg * nStar :=
  Int.mul_nonneg h hs

theorem blowup_c5_square_order : (5 : Int) * 2 * 2 = 20 := rfl

theorem claw_free_published_vs_en (d : Int) (hd : 8 <= d) :
    9 * d * d + 8 * d <= 10 * d * d := by
  have h0 : 0 <= d := Int.le_trans (Int.le.intro 8 rfl) hd
  have hm := Int.mul_le_mul_of_nonneg_right hd h0
  have he : 9 * d * d + 8 * d <= 9 * d * d + d * d := Int.add_le_add_left hm (9 * d * d)
  have he2 : 9 * d * d + d * d = 10 * d * d := by
    have c1 : 9 * d * d = 9 * (d * d) := Int.mul_assoc 9 d d
    have c2 : 10 * d * d = (9 + 1) * (d * d) := by rw [Int.mul_assoc]; rfl
    rw [c1, c2, Int.add_mul, Int.one_mul]
  rw [← he2]
  exact he

theorem published_above_zero (d : Int) (hd : 0 <= d) :
    0 <= 9 * d * d + 8 * d :=
  Int.add_nonneg (Int.mul_nonneg (Int.mul_nonneg (Int.le.intro 9 rfl) hd) hd)
    (Int.mul_nonneg (Int.le.intro 8 rfl) hd)

theorem k1n_threshold_formula (n : Int) :
    (2 * n - 3) + 2 = 2 * n - 1 := by
  rw [Int.sub_eq_add_neg, Int.add_assoc]
  rw [show (-3 : Int) + 2 = -1 from rfl, ← Int.sub_eq_add_neg]

theorem induced_matchings_sum_monotone (m1 m2 : Int) (h : m1 <= m2) :
    0 <= m2 - m1 :=
  Int.sub_nonneg_of_le h

theorem bipartite_subcase_k22_count (a b : Int) (ha : 0 <= a) (hb : 0 <= b) :
    0 <= a * b :=
  Int.mul_nonneg ha hb

theorem max_degree_zero_no_edges : (5 : Int) * (0 * 0) = 0 := rfl

end ForbiddenStarStrongEdge
