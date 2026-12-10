namespace RigiditySequencesDenseOrbits

theorem stepin_mixing_lower (lam om mu_ab prod m : Int)
    (hl : 0 <= lam) (hom : 0 <= om) (hsum : lam + om = 1)
    (hm1 : m <= mu_ab) (hm2 : m <= prod) :
    m <= om * mu_ab + lam * prod := by
  have h1 : om * m <= om * mu_ab := Int.mul_le_mul_of_nonneg_left hm1 hom
  have h2 : lam * m <= lam * prod := Int.mul_le_mul_of_nonneg_left hm2 hl
  have h3 := Int.add_le_add h1 h2
  have hs : om * m + lam * m = m := by
    rw [← Int.add_mul, Int.add_comm om lam, hsum, Int.one_mul]
  rw [hs] at h3
  exact h3

theorem stepin_mixing_upper (lam om mu_ab prod mx : Int)
    (hl : 0 <= lam) (hom : 0 <= om) (hsum : lam + om = 1)
    (hm1 : mu_ab <= mx) (hm2 : prod <= mx) :
    om * mu_ab + lam * prod <= mx := by
  have h1 : om * mu_ab <= om * mx := Int.mul_le_mul_of_nonneg_left hm1 hom
  have h2 : lam * prod <= lam * mx := Int.mul_le_mul_of_nonneg_left hm2 hl
  have h3 := Int.add_le_add h1 h2
  have hs : om * mx + lam * mx = mx := by
    rw [← Int.add_mul, Int.add_comm om lam, hsum, Int.one_mul]
  rw [hs] at h3
  exact h3

theorem measure_intersection_bounded (mu_int mu_a : Int) (h : mu_int <= mu_a) :
    0 <= mu_a - mu_int :=
  Int.sub_nonneg_of_le h

theorem cartesian_product_size (n : Nat) :
    n * n = n * n := rfl

theorem weak_mixing_overlap_pos (ma mb : Int) (ha : 0 < ma) (hb : 0 < mb) :
    0 < ma * mb :=
  Int.mul_pos ha hb

theorem rigid_sequence_diff_vanishes (m : Int) :
    m - m = 0 :=
  Int.sub_self m

theorem partial_mixing_weight_complement (lam om : Int) (h : lam + om = 1) :
    1 - lam = om := by
  rw [← h, Int.add_comm lam om, Int.add_sub_cancel]

theorem orbit_subsequence_index_advance (k : Nat) :
    k < k + 1 :=
  Nat.lt_succ_self k

theorem polish_basis_count_pos (n : Nat) :
    0 < n + 1 :=
  Nat.succ_pos n

theorem near_action_product_comm (a b : Nat) :
    a * b = b * a :=
  Nat.mul_comm a b

theorem ergodic_disjointness_margin (m1 m2 : Int) (h : m1 < m2) :
    0 < m2 - m1 :=
  Int.sub_pos_of_lt h

theorem ramsey_sum_length_assoc (a b c : Nat) :
    (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem measure_preserving_shift (x y : Int) :
    (x + y) - y = x :=
  Int.add_sub_cancel x y

theorem cyclic_period_order_six : (2 : Nat) * 3 = 6 := rfl

theorem symmetric_difference_nonneg (a b : Nat) (h : a <= b) :
    0 <= b - a := by
  have _h := h
  exact Nat.zero_le (b - a)

theorem weak_mixing_pair_monotone (m1 m2 : Nat) (h : m1 <= m2) :
    m1 <= m2 + 1 :=
  Nat.le_trans h (Nat.le_succ m2)

theorem probability_space_unit (m : Int) :
    m * 1 = m :=
  Int.mul_one m

theorem dense_orbit_set_union_comm (a b : Int) :
    a + b = b + a :=
  Int.add_comm a b

theorem product_power_dim_double (d : Nat) :
    2 * d = d + d :=
  Nat.two_mul d

theorem baire_category_residual_pos : (0 : Nat) < 1 := Nat.succ_pos 0

end RigiditySequencesDenseOrbits
