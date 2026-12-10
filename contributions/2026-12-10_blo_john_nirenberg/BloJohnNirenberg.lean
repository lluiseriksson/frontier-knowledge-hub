namespace BloJohnNirenberg

theorem blo_oscillation_nonneg (f_avg f_inf : Int) (h : f_inf <= f_avg) :
    0 <= f_avg - f_inf :=
  Int.sub_nonneg_of_le h

theorem bmo_double_oscillation_bound (osc blo : Int) (h : osc <= 2 * blo) :
    0 <= 2 * blo - osc :=
  Int.sub_nonneg_of_le h

theorem median_l1_dominates_mean (lm lf : Int) (h : lm <= lf) :
    0 <= lf - lm :=
  Int.sub_nonneg_of_le h

theorem dyadic_maximal_pointwise_dom (f md : Int) (h : f <= md) :
    0 <= md - f :=
  Int.sub_nonneg_of_le h

theorem constant_function_zero_osc (c : Int) : c - c = 0 := Int.sub_self c

theorem cube_measure_positive (q : Int) (hq : 0 < q) :
    0 <= q :=
  Int.le_of_lt hq

theorem john_nirenberg_p_lower (p : Nat) (hp : 1 <= p) :
    0 < p :=
  Nat.lt_of_lt_of_le (Nat.zero_lt_succ 0) hp

theorem partition_cube_count_pos (k : Nat) : 0 < k + 1 := Nat.zero_lt_succ k

theorem weak_lp_scaling_nonneg (a q : Int) (ha : 0 <= a) (hq : 0 <= q) :
    0 <= a * q :=
  Int.mul_nonneg ha hq

theorem inclusion_strict_gap (a b : Int) (h : a < b) :
    0 < b - a :=
  Int.sub_pos_of_lt h

theorem triangle_osc_shift (f c fq : Int) :
    (f - fq) + (fq - c) = f - c := by
  simp only [Int.sub_eq_add_neg]
  have g : f + -fq + (fq + -c) = f + -c + (-fq + fq) := by ac_rfl
  rw [g, Int.add_left_neg, Int.add_zero]

theorem dyadic_subcube_split (q1 q2 tot : Nat) (h : q1 + q2 = tot) :
    tot - q1 = q2 := by
  rw [<- h, Nat.add_sub_cancel_left]

theorem maximal_sharp_nonneg (s : Int) (hs : 0 <= s) :
    0 <= 2 * s :=
  Int.mul_nonneg (Int.le.intro 2 rfl) hs

theorem essinf_lower_bound (f inf_f : Int) (h : inf_f <= f) :
    0 <= f - inf_f :=
  Int.sub_nonneg_of_le h

theorem cube_sum_comm (a b : Int) :
    a + b = b + a :=
  Int.add_comm a b

theorem oscillation_integral_assoc (a b c : Int) :
    (a + b) + c = a + (b + c) :=
  Int.add_assoc a b c

theorem zero_essinf_positive_func (f : Int) (hf : 0 <= f) :
    0 <= f - 0 := by
  rw [Int.sub_zero]
  exact hf

theorem dyadic_generation_step (k : Nat) : k < k + 1 := Nat.lt_succ_self k

theorem doubling_constant_two : (1 : Nat) + 1 = 2 := rfl

theorem blo_vs_bmo_factor (a b : Int) (h : a <= b) :
    2 * a <= 2 * b :=
  Int.mul_le_mul_of_nonneg_left h (Int.le.intro 2 rfl)

end BloJohnNirenberg
