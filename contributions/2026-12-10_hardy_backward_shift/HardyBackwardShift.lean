namespace HardyBackwardShift

theorem backward_shift_norm_drop (n0 a0 : Int) (ha : 0 <= a0 * a0) :
    n0 <= n0 + a0 * a0 := by
  have ht := Int.add_le_add_left ha n0
  rw [Int.add_zero] at ht
  exact ht

theorem backward_shift_norm_identity (rem keep tot : Int)
    (h : rem + keep = tot) :
    keep = tot - rem := by
  apply Int.add_left_cancel (a := rem)
  rw [h, Int.add_comm rem (tot - rem), Int.sub_add_cancel]

theorem shift_annihilates_const (a0 : Int) :
    (a0 - a0) = 0 :=
  Int.sub_self a0

theorem discrete_laplacian_superharmonic (uL uM uR : Int)
    (h : uL + uR <= 2 * uM) :
    0 <= 2 * uM - (uL + uR) :=
  Int.sub_nonneg_of_le h

theorem discrete_harmonic_above_obstacle (uL uM uR vM : Int)
    (h1 : uL + uR = 2 * uM) (hobs : vM < uM) :
    2 * uM - (uL + uR) = 0 ∧ 0 < uM - vM :=
  ⟨by rw [h1, Int.sub_self], Int.sub_pos_of_lt hobs⟩

theorem superharmonic_majorant_ge (u v : Int) (h : v <= u) :
    0 <= u - v :=
  Int.sub_nonneg_of_le h

theorem holder_conjugate_cleared (p q : Int)
    (h : p + q = p * q) :
    (p - 1) * (q - 1) = 1 := by
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add]
  simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg, Int.one_mul, Int.mul_one]
  have comb : p * q + -q + (-p + 1) = (p + q + (-p + -q)) + 1 := by
    rw [← h]
    ac_rfl
  rw [comb]
  have cz : p + q + (-p + -q) = (p + -p) + (q + -q) := by ac_rfl
  rw [cz, Int.add_right_neg, Int.add_right_neg, Int.add_zero, Int.zero_add]

theorem critical_riesz_exp_identity (p : Int) (hp : 1 <= p) :
    0 <= 4 * (p - 1) :=
  Int.mul_nonneg (Int.le.intro 4 rfl) (Int.sub_nonneg_of_le hp)

theorem riesz_norm_monotone (p1 p2 : Int) (h : p1 <= p2) :
    0 <= p2 - p1 :=
  Int.sub_nonneg_of_le h

theorem hardy_hp_monotone_nesting (hq hp : Int) (h : hq <= hp) :
    0 <= hp - hq :=
  Int.sub_nonneg_of_le h

theorem discrepancy_set_inclusion (dU dV : Int) (h : dU <= dV) :
    0 <= dV - dU :=
  Int.sub_nonneg_of_le h

theorem outer_factor_modulus_sq (reF imF : Int) :
    0 <= reF * reF + imF * imF := by
  have sq : ∀ x : Int, 0 <= x * x := by
    intro x
    match Int.le_total 0 x with
    | Or.inl h => exact Int.mul_nonneg h h
    | Or.inr h =>
      have hn : 0 <= -x := by
        have ht := Int.add_le_add_right h (-x)
        rw [Int.zero_add, Int.add_right_neg] at ht
        exact ht
      have hs : (-x) * (-x) = x * x := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
      rw [← hs]
      exact Int.mul_nonneg hn hn
  exact Int.add_nonneg (sq reF) (sq imF)

theorem inner_function_contraction (w : Int) (h : w * w <= 1) :
    0 <= 1 - w * w :=
  Int.sub_nonneg_of_le h

theorem reflection_sign_antisym (s1 s2 : Int) (h : s2 = -s1) :
    s1 + s2 = 0 := by
  rw [h, Int.add_right_neg]

theorem blaschke_factor_zero_at_root (a : Int) :
    (a - a) * (a - a) = 0 := by
  rw [Int.sub_self, Int.mul_zero]

theorem extremal_norm_nonneg (c : Int) :
    0 <= c * c :=
  outer_factor_modulus_sq c 0 |> fun h => by
    rw [Int.mul_zero, Int.add_zero] at h
    exact h

theorem parseval_two_terms_comm (a0 a1 : Int) :
    a0 * a0 + a1 * a1 = a1 * a1 + a0 * a0 :=
  Int.add_comm (a0 * a0) (a1 * a1)

theorem iterated_shift_index_step (n : Nat) :
    n + 1 - 1 = n :=
  Nat.add_sub_cancel n 1

theorem zero_taylor_zero_norm : (0 : Int) * 0 = 0 := rfl

theorem unit_circle_p2_self_dual : (2 - 1 : Int) * (2 - 1) = 1 := rfl

end HardyBackwardShift
