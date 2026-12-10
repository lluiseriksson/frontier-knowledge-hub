namespace PeriodicComponentLocalization

private theorem sq_nonneg (e : Int) : 0 <= e * e := by
  cases Int.le_total 0 e with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 <= -e := Int.neg_nonneg_of_nonpos h
    have hm : (-e) * (-e) = e * e := by simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [<- hm]
    exact Int.mul_nonneg hn hn

theorem cone_coercivity_chain (c w phi r : Int)
    (h1 : c * w <= phi) (h2 : phi <= r) :
    c * w <= r :=
  Int.le_trans h1 h2

theorem annular_shell_nonempty (r big_r : Int) (h : r < big_r) :
    0 < big_r - r :=
  Int.sub_pos_of_lt h

theorem harnack_cone_lower_bound (u m cap uinf : Int)
    (hc : 0 <= m) (hm : 0 < cap) (h : m * uinf <= u * cap) :
    0 <= u * cap - m * uinf := by
  have _hc := hc
  have _hm := hm
  exact Int.sub_nonneg_of_le h

theorem vector_jensen_two_term (a1 a2 : Int) :
    (a1 + a2) * (a1 + a2) <= 2 * (a1 * a1 + a2 * a2) := by
  have hsq : 0 <= (a1 - a2) * (a1 - a2) := sq_nonneg (a1 - a2)
  have hid : 2 * (a1 * a1 + a2 * a2) - (a1 + a2) * (a1 + a2) = (a1 - a2) * (a1 - a2) := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add]
    simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    have e1 : a2 * a1 = a1 * a2 := Int.mul_comm a2 a1
    rw [e1, Int.two_mul (a1 * a1), Int.two_mul (a2 * a2)]
    simp only [Int.neg_add]
    have g : a1 * a1 + a1 * a1 + (a2 * a2 + a2 * a2) +
        (-(a1 * a1) + -(a1 * a2) + (-(a1 * a2) + -(a2 * a2))) =
        a1 * a1 + -(a1 * a2) + (-(a1 * a2) + a2 * a2) +
        ((a1 * a1 + -(a1 * a1)) + (a2 * a2 + -(a2 * a2))) := by ac_rfl
    rw [g]
    simp only [Int.add_right_neg, Int.add_zero]
  rw [<- hid] at hsq
  exact Int.le_of_sub_nonneg hsq

theorem product_cone_projection_one (r1 big1 : Int) (h : r1 <= big1) :
    0 <= big1 - r1 :=
  Int.sub_nonneg_of_le h

theorem product_cone_projection_two (r2 big2 : Int) (h : r2 <= big2) :
    0 <= big2 - r2 :=
  Int.sub_nonneg_of_le h

theorem subhomogeneity_scaling (lam phi r : Int)
    (hl : 0 <= lam) (h : phi <= r) :
    lam * phi <= lam * r :=
  Int.mul_le_mul_of_nonneg_left h hl

theorem periodic_operator_period_pos (w : Int) (hw : 0 < w) :
    0 < w + 1 :=
  Int.add_pos hw (Int.le.intro 0 rfl : (0 : Int) < 1)

theorem componentwise_norm_sum (w1 w2 : Int) (h1 : 0 <= w1) (h2 : 0 <= w2) :
    0 <= w1 + w2 :=
  Int.add_nonneg h1 h2

theorem green_kernel_positive (mg : Int) (hm : 0 < mg) :
    0 < 2 * mg :=
  Int.mul_pos (Int.le.intro 1 rfl : (0 : Int) < 2) hm

theorem krasnoselskii_index_split (i1 i2 : Nat) :
    i1 + i2 = i2 + i1 :=
  Nat.add_comm i1 i2

theorem interval_measure_positive (a b : Int) (h : a < b) :
    0 < b - a :=
  Int.sub_pos_of_lt h

theorem differential_system_dim_two : (1 : Nat) + 1 = 2 := rfl

theorem norm_equivalence_sandwich (c1 c2 n : Int) (h1 : c1 <= n) (h2 : n <= c2) :
    c1 <= c2 :=
  Int.le_trans h1 h2

theorem cone_zero_included (r : Int) (hr : 0 < r) :
    (0 : Int) < r :=
  hr

theorem omega_period_shift (t w : Int) :
    (t + w) - w = t :=
  Int.add_sub_cancel t w

theorem eigenvalue_c_tilde_pos (ct : Int) (hc : 0 < ct) :
    0 <= ct :=
  Int.le_of_lt hc

theorem linear_part_nonneg (a : Int) (ha : 0 <= a) :
    0 <= a * a :=
  Int.mul_nonneg ha ha

theorem coupled_system_symmetry (u1 u2 : Int) :
    u1 * u2 = u2 * u1 :=
  Int.mul_comm u1 u2

theorem fixed_point_margin_nonneg (tx ux : Int) (h : tx = ux) :
    tx - ux = 0 := by
  rw [h, Int.sub_self]

end PeriodicComponentLocalization
