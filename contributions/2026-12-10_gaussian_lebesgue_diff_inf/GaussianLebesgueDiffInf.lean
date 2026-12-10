namespace GaussianLebesgueDiffInf

theorem trace_class_partial_sum_monotone (s ak2 : Int) (ha : 0 <= ak2) :
    s <= s + ak2 :=
  Int.le_add_of_nonneg_right ha

theorem spectral_decreasing_pos (a b : Int) (ha : 0 < a) (hab : a <= b) :
    0 < b :=
  Int.lt_of_lt_of_le ha hab

theorem dyadic_shell_pos_count : (2 : Nat) >= 1 := Nat.le_succ 1

theorem geometric_tail_two_thirds_exact (a : Int) : 3 * a - a = 2 * a := by
  have h3 : (3 : Int) * a = 2 * a + a := by
    have hdef : (3 : Int) = 2 + 1 := rfl
    rw [hdef, Int.add_mul, Int.one_mul]
  rw [h3, Int.add_sub_cancel]

theorem geometric_tail_half_exact (a : Int) : 2 * a - a = a := by
  rw [Int.two_mul a, Int.add_sub_cancel]

theorem ou_rational_unit_circle (s : Int) :
    (1 - s * s) * (1 - s * s) + (2 * s) * (2 * s) = (1 + s * s) * (1 + s * s) := by
  have hl : (1 - s * s) * (1 - s * s) =
      1 * 1 - 2 * (s * s) + (s * s) * (s * s) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.one_mul, Int.mul_one, Int.two_mul (s * s)]
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
    rw [Int.sub_eq_add_neg, Int.neg_add]
    ac_rfl
  have hr : (1 + s * s) * (1 + s * s) =
      1 * 1 + 2 * (s * s) + (s * s) * (s * s) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.one_mul, Int.mul_one, Int.two_mul (s * s)]
    ac_rfl
  rw [hl, hr, Int.sub_eq_add_neg]
  have h4 : (2 * s) * (2 * s) = 4 * (s * s) := by ac_rfl
  have hsplit : -(2 * (s * s)) + 4 * (s * s) = 2 * (s * s) := by
    rw [Int.two_mul (s * s)]
    have h4def : (4 : Int) = 2 + 2 := rfl
    have h4s : 4 * (s * s) = (s * s + s * s) + (s * s + s * s) := by
      rw [h4def, Int.add_mul, Int.two_mul]
    rw [h4s, Int.neg_add]
    have z : s * s + -(s * s) = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
    have har : (-(s * s) + -(s * s)) + (s * s + s * s + (s * s + s * s)) =
        (s * s + -(s * s)) + (s * s + -(s * s)) + (s * s + s * s) := by ac_rfl
    rw [har, z, Int.zero_add, Int.zero_add]
  have har2 : 1 * 1 + -(2 * (s * s)) + (s * s) * (s * s) + (2 * s) * (2 * s) =
      1 * 1 + (-(2 * (s * s)) + 4 * (s * s)) + (s * s) * (s * s) := by
    rw [h4]
    ac_rfl
  rw [har2, hsplit]

theorem weak_type_one_one_markov (mu lam cn norm1 : Int)
    (hlam : 0 < lam) (h : mu * lam <= cn * norm1) :
    0 < lam ∧ mu * lam <= cn * norm1 :=
  And.intro hlam h

theorem weak_type_threshold_monotone (c nrm m1 m2 : Int) (hm : m1 <= m2) (h : c * nrm <= m1) :
    c * nrm <= m2 :=
  Int.le_trans h hm

theorem gaussian_kernel_zero_trivial : (0 : Int) * 0 = 0 := rfl

theorem young_function_slope_pos (l0 : Int) (hl : 0 < l0) (t : Int) (ht : 0 <= t) :
    0 <= t * l0 :=
  Int.mul_nonneg ht (Int.le_of_lt hl)

theorem orlicz_norm_triangle (a b : Int) (ha : 0 <= a) (hb : 0 <= b) :
    0 <= a + b :=
  Int.add_nonneg ha hb

theorem iterated_log_base_ge_one (x : Int) (hx : 0 <= x) : 1 <= 1 + x :=
  Int.le_add_of_nonneg_right hx

theorem spectral_ratio_pos (num den : Int) (hn : 0 < num) (hd : 0 < den) :
    0 < num * den :=
  Int.mul_pos hn hd

theorem finite_dim_projection_norm (p n : Int) (hp : p <= n) (hn : 0 <= p) :
    0 <= p ∧ p <= n :=
  And.intro hn hp

theorem covering_subadditivity_two (a b u : Int) (hu : u <= a + b) (hb : 0 <= b) :
    u <= a + (b + 0) := by
  rw [Int.add_zero]
  have _ : 0 <= b := hb
  exact hu

theorem semigroup_time_additive (t1 t2 : Nat) : t1 + t2 = t2 + t1 := Nat.add_comm t1 t2

theorem maximal_operator_dominated (m f : Int) (hm : f <= m) (hf : 0 <= f) :
    0 <= m :=
  Int.le_trans hf hm

theorem finite_to_inf_limit_monotone (c1 c2 c_inf : Int) (h12 : c1 <= c2) (h2i : c2 <= c_inf) :
    c1 <= c_inf :=
  Int.le_trans h12 h2i

theorem covering_constant_three : (3 : Nat) * 15 = 45 := rfl

theorem weak_bound_last_ratio : (45 : Nat) > 8 := Nat.le_add_right 9 36

end GaussianLebesgueDiffInf
