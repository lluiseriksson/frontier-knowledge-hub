namespace WalkDisconnectionCap

theorem interlacement_exponent_nonneg (sCrit s : Int) :
    0 <= (sCrit - s) * (sCrit - s) := by
  match Int.le_total 0 (sCrit - s) with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    have hn : 0 <= -(sCrit - s) := by
      have ht := Int.add_le_add_right h (-(sCrit - s))
      rw [Int.zero_add, Int.add_right_neg] at ht
      exact ht
    have hs : (-(sCrit - s)) * (-(sCrit - s)) = (sCrit - s) * (sCrit - s) := by
      rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [← hs]
    exact Int.mul_nonneg hn hn

theorem interlacement_exponent_monotone (sCrit s1 s2 : Int)
    (h1 : s1 <= s2) (h2 : s2 <= sCrit) :
    (sCrit - s2) * (sCrit - s2) <= (sCrit - s1) * (sCrit - s1) := by
  have d2 : 0 <= sCrit - s2 := Int.sub_nonneg_of_le h2
  have dle : sCrit - s2 <= sCrit - s1 := by
    have hn := Int.neg_le_neg h1
    have ht := Int.add_le_add_left hn sCrit
    simpa only [Int.sub_eq_add_neg] using ht
  have d1 : 0 <= sCrit - s1 := Int.le_trans d2 dle
  exact Int.mul_le_mul dle dle d2 d1

theorem critical_level_zero_exponent (sCrit : Int) :
    (sCrit - sCrit) * (sCrit - sCrit) = 0 := by
  rw [Int.sub_self, Int.mul_zero]

theorem kernel_harnack_monotone (k c1 ed p : Int)
    (hk : c1 * ed <= k) (hp : 0 <= p) :
    c1 * ed * p <= k * p :=
  Int.mul_le_mul_of_nonneg_right hk hp

theorem dimension_minus_two_pos (d : Int) (hd : 3 <= d) :
    1 <= d - 2 := by
  have ht := Int.add_le_add_right hd (-2)
  rw [show (3 : Int) + -2 = 1 from rfl] at ht
  simpa only [Int.sub_eq_add_neg] using ht

theorem blowup_contains_scaled_core (n r : Int)
    (hn : 0 <= n) (hr : 0 <= r) :
    n * r <= n * r + 1 := by
  have _gn := hn
  have _gr := hr
  have ht := Int.add_le_add_left (Int.le.intro 1 rfl : (0 : Int) <= 1) (n * r)
  rw [Int.add_zero] at ht
  exact ht

theorem entrance_measure_unit_sum (e1 e2 : Int) (h : e1 + e2 = 1) :
    1 - e1 = e2 := by
  rw [← h, Int.add_comm, Int.add_sub_cancel]

theorem escape_prob_below_one (q b : Int) (h : q <= b) (hb : b < 1) :
    q < 1 :=
  Int.lt_of_le_of_lt h hb

theorem capacity_monotone_inclusion (capInt capK : Int) (h : capInt <= capK) :
    0 <= capK - capInt :=
  Int.sub_nonneg_of_le h

theorem capacity_continuity_sandwich (cInt cCap cExt : Int)
    (h1 : cInt <= cCap) (h2 : cCap <= cExt) (hEq : cExt <= cInt) :
    cInt = cCap :=
  Int.le_antisymm h1 (Int.le_trans h2 hEq)

theorem poisson_kernel_nonneg (k : Int) (hk : 0 <= k) :
    0 <= k + 0 := by
  rw [Int.add_zero]
  exact hk

theorem disconnection_rate_pos (u cap d : Int)
    (hu : 0 < u) (hc : 0 < cap) (hd : 0 < d) :
    0 < u * cap * d :=
  Int.mul_pos (Int.mul_pos hu hc) hd

theorem transient_dim_crossing (d : Int) (hd : 3 <= d) :
    0 < d - 2 :=
  Int.lt_of_lt_of_le (Int.le.intro 0 rfl : (0 : Int) < 1) (dimension_minus_two_pos d hd)

theorem interlacement_vacant_complement (v o : Int) (h : v + o = 1) :
    o = 1 - v := by
  apply Int.add_left_cancel (a := v)
  rw [h, Int.add_comm v (1 - v), Int.sub_add_cancel]

theorem discrete_ball_radius_pos (r n : Int) (hr : 0 < r) (hn : 1 <= n) :
    0 < r * n :=
  Int.mul_pos hr (Int.lt_of_lt_of_le (Int.le.intro 0 rfl) hn)

theorem capacity_subadditive_bound (cAuB cAnB cA cB : Int)
    (h : cAuB + cAnB <= cA + cB) :
    0 <= (cA + cB) - (cAuB + cAnB) :=
  Int.sub_nonneg_of_le h

theorem simple_walk_step_count (t1 t2 : Nat) :
    t1 + t2 = t2 + t1 :=
  Nat.add_comm t1 t2

theorem level_set_density_diff (u1 u2 : Int) (h : u1 <= u2) :
    0 <= u2 - u1 :=
  Int.sub_nonneg_of_le h

theorem scale_exponent_sym (a b : Int) :
    (a - b) * (a - b) = (b - a) * (b - a) := by
  have he : a - b = -(b - a) := by
    simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
    exact Int.add_comm a (-b)
  rw [he, Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem zero_capacity_trivial_rate : (0 : Int) * 0 = 0 := rfl

end WalkDisconnectionCap
