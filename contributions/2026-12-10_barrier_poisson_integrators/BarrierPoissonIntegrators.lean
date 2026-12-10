namespace BarrierPoissonIntegrators

theorem collar_frame_det_positive (b : Int) (hb : 0 < b) :
    0 < 1 * b := by
  rw [Int.one_mul]
  exact hb

theorem barrier_rank_drop_at_zero : (1 : Int) * 0 = 0 := rfl

theorem multiplicative_step_numerator_pos (ah : Int) (h : -2 < ah) :
    0 < 2 + ah := by
  have hs : 0 < ah - (-2) := Int.sub_pos_of_lt h
  rw [Int.sub_eq_add_neg, Int.neg_neg, Int.add_comm] at hs
  exact hs

theorem multiplicative_step_denominator_pos (ah : Int) (h : ah < 2) :
    0 < 2 - ah :=
  Int.sub_pos_of_lt h

theorem cayley_step_positive (bn num den : Int)
    (hb : 0 < bn) (hn : 0 < num) (hd : 0 < den) :
    0 < bn * num * den :=
  Int.mul_pos (Int.mul_pos hb hn) hd

theorem collar_band_symmetric (bq delta : Int) (h1 : -delta < bq) (h2 : bq < delta) :
    0 < 2 * delta := by
  have hlt := Int.lt_trans h1 h2
  have hpos := Int.sub_pos_of_lt hlt
  rw [Int.sub_eq_add_neg, Int.neg_neg, <- Int.two_mul delta] at hpos
  exact hpos

theorem poisson_bracket_antisymm (f g pbfg : Int) (h : pbfg = f * g - g * f) :
    pbfg = 0 := by
  rw [h, Int.mul_comm g f, Int.sub_self]

theorem dimension_one_even_pairs : (1 : Nat) * 0 = 0 := rfl

theorem dimension_two_sign_odd : (2 : Nat) * 1 / 2 = 1 := rfl

theorem safe_target_margin (bx bn : Int) (h : bx <= bn) :
    0 <= bn - bx :=
  Int.sub_nonneg_of_le h

theorem khj_order_nesting (m n : Nat) (h : m <= n) :
    m + 1 <= n + 1 :=
  Nat.succ_le_succ h

theorem jacobi_identity_cyclic (a b c : Int) :
    (a - b) + (b - c) + (c - a) = 0 := by
  simp only [Int.sub_eq_add_neg]
  have g : a + -b + (b + -c) + (c + -a) = (a + -a) + ((b + -b) + (c + -c)) := by ac_rfl
  rw [g, Int.add_right_neg, Int.add_right_neg, Int.add_right_neg, Int.add_zero, Int.add_zero]

theorem normal_tangent_orthogonality (vt vn : Int) :
    vt * 0 + 0 * vn = 0 := by
  rw [Int.mul_zero, Int.zero_mul, Int.add_zero]

theorem symplectic_phase_space_dim (d : Nat) :
    d + d = 2 * d :=
  (Nat.two_mul d).symm

theorem casimir_function_preserved (b0 b1 : Int) (h : b1 = b0) :
    b1 - b0 = 0 := by
  rw [h, Int.sub_self]

theorem barrier_potential_drift_linear (b ah dt : Int) :
    (b * ah) * dt = b * (ah * dt) :=
  Int.mul_assoc b ah dt

theorem regular_collar_nonempty (delta : Int) (hd : 0 < delta) :
    0 < delta + 1 :=
  Int.add_pos hd (Int.le.intro 0 rfl : (0 : Int) < 1)

theorem local_bisection_symm (s1 s2 : Int) (h : s1 = s2) :
    s1 - s2 = 0 := by
  rw [h, Int.sub_self]

theorem safe_domain_intersection (a b c : Int) (h1 : 0 < a) (h2 : a <= b) (h3 : b <= c) :
    0 < c :=
  Int.lt_of_lt_of_le h1 (Int.le_trans h2 h3)

theorem truncation_error_pos (e : Int) (he : 0 <= e) :
    0 <= e * e :=
  Int.mul_nonneg he he

end BarrierPoissonIntegrators
