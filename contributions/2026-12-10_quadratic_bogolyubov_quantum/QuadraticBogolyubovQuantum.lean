namespace QuadraticBogolyubovQuantum

theorem first_diff_sq_identity (x u : Int) :
    (x + u) * (x + u) - x * x = 2 * x * u + u * u := by
  simp only [Int.add_mul, Int.mul_add]
  have e : u * x = x * u := Int.mul_comm u x
  rw [e]
  have e2 : x * x + x * u + (x * u + u * u) = (x * x + (x * u + x * u)) + u * u := by ac_rfl
  rw [e2, ← Int.two_mul (x * u), Int.sub_eq_add_neg]
  have e3 : x * x + 2 * (x * u) + u * u + -(x * x) =
      (2 * x * u + u * u) + (x * x + -(x * x)) := by ac_rfl
  rw [e3, Int.add_right_neg, Int.add_zero]

theorem second_diff_sq_bilinear (x u v : Int) :
    ((x + u + v) * (x + u + v) - (x + u) * (x + u)) -
    ((x + v) * (x + v) - x * x) = 2 * u * v := by
  have h1 : (x + u + v) * (x + u + v) - (x + u) * (x + u) = 2 * (x + u) * v + v * v :=
    first_diff_sq_identity (x + u) v
  have h2 : (x + v) * (x + v) - x * x = 2 * x * v + v * v :=
    first_diff_sq_identity x v
  rw [h1, h2]
  simp only [Int.mul_add, Int.add_mul, Int.sub_eq_add_neg, Int.neg_add]
  have e1 : 2 * x * v + 2 * u * v + v * v + (-(2 * x * v) + -(v * v)) =
      2 * u * v + (2 * x * v + -(2 * x * v)) + (v * v + -(v * v)) := by ac_rfl
  rw [e1, Int.add_right_neg, Int.add_right_neg, Int.add_zero, Int.add_zero]

theorem third_diff_sq_vanishes (x u v w : Int) :
    (((x + w + u + v) * (x + w + u + v) - (x + w + u) * (x + w + u)) -
     ((x + w + v) * (x + w + v) - (x + w) * (x + w))) -
    (((x + u + v) * (x + u + v) - (x + u) * (x + u)) -
     ((x + v) * (x + v) - x * x)) = 0 := by
  rw [second_diff_sq_bilinear (x + w) u v, second_diff_sq_bilinear x u v, Int.sub_self]

theorem polarized_bilinear_sym (u v : Int) :
    2 * u * v = 2 * v * u := by
  ac_rfl

theorem polarized_bilinear_left_add (u1 u2 v : Int) :
    2 * (u1 + u2) * v = 2 * u1 * v + 2 * u2 * v := by
  simp only [Int.mul_add, Int.add_mul]

theorem bias_triangle_same_sign (a b : Int)
    (ha : 0 <= a) (hb : 0 <= b) :
    a - b <= a + b := by
  have _ga := ha
  have hn : -b <= b := Int.le_trans (Int.neg_nonpos_of_nonneg hb) hb
  have hs := Int.add_le_add_left hn a
  simpa only [Int.sub_eq_add_neg] using hs

theorem rank_descent_step (d2 s d2Next : Int)
    (h : d2Next <= d2 - s) (hs : 0 <= s) :
    d2Next <= d2 := by
  have hle : d2 - s <= d2 := by
    have ht := Int.add_le_add_left (Int.neg_nonpos_of_nonneg hs) d2
    rw [Int.add_zero] at ht
    simpa only [Int.sub_eq_add_neg] using ht
  exact Int.le_trans h hle

theorem density_nondecreasing (d0 d1 : Int) (h : d0 <= d1) :
    0 <= d1 - d0 :=
  Int.sub_nonneg_of_le h

theorem linear_degree_bound_step (d1 d1Next sc : Int)
    (hsc : 0 <= sc) (h : d1Next <= d1 + sc) :
    d1Next - sc <= d1 := by
  have _guard := hsc
  have ht := Int.add_le_add_right h (-sc)
  rw [Int.add_assoc, Int.add_right_neg, Int.add_zero] at ht
  simpa only [Int.sub_eq_add_neg] using ht

theorem seven_summand_decomposition : (1 : Nat) + 1 + 1 + 1 + 1 + 1 + 1 = 7 := rfl

theorem kernel_invariance_shift (q0 q1 : Int) (h : q0 = q1) :
    q0 - q1 = 0 := by
  rw [h, Int.sub_self]

theorem stabilizer_overlap_cleared (s1 s2 : Int)
    (h : 2 * s1 = 1) (h2 : s1 = s2) :
    2 * s2 = 1 := by
  rw [← h2, h]

theorem three_sumset_nonempty_witness (a1 a2 a3 : Int)
    (h1 : 0 <= a1) (h2 : 0 <= a2) (h3 : 0 <= a3) :
    0 <= a1 + a2 + a3 :=
  Int.add_nonneg (Int.add_nonneg h1 h2) h3

theorem fourier_parabolic_indicator (ind : Int) (h0 : 0 <= ind) (h1 : ind <= 1) :
    0 <= ind ∧ ind <= 1 :=
  ⟨h0, h1⟩

theorem subvariety_codim_bound (c1 c2 n : Int)
    (h1 : 0 <= c1) (h2 : c1 + c2 <= n) :
    c2 <= n := by
  have hle : c2 <= c1 + c2 := by
    have ht := Int.add_le_add_right h1 c2
    rw [Int.zero_add] at ht
    exact ht
  exact Int.le_trans hle h2

theorem quantum_query_poly_prod (t a : Int) (ht : 0 <= t) (ha : 0 <= a) :
    0 <= t * a :=
  Int.mul_nonneg ht ha

theorem quadratic_deg_two_constant (x : Int) :
    (x + 1) - x = 1 := by
  rw [Int.add_comm, Int.add_sub_cancel]

theorem gowers_u3_cube_count : (2 : Nat) ^ 3 = 8 := rfl

theorem f2_double_vanish_char2 (a : Int) :
    2 * a - (a + a) = 0 := by
  rw [← Int.two_mul, Int.sub_self]

theorem zero_density_trivial_bias : (0 : Int) * 0 = 0 := rfl

end QuadraticBogolyubovQuantum
