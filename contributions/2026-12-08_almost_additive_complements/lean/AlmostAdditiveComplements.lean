namespace AlmostAdditiveComplements

def sumTwoSq (u v : Nat) : Nat := u * u + v * v

theorem erdos_prachar_prev_equiv (pm1 pn n : Nat) (hn : 2 ≤ n)
    (hgap : pm1 < (pn - pm1) * (n - 1)) :
    pm1 * n < pn * (n - 1) := by
  have h1 : 1 ≤ n := Nat.le_trans (by decide : 1 ≤ 2) hn
  have hnm : n - 1 + 1 = n := Nat.sub_add_cancel h1
  have hle : pm1 ≤ pn := by
    cases Nat.lt_or_ge pn pm1 with
    | inl hlt =>
      have hz : pn - pm1 = 0 := Nat.sub_eq_zero_of_le (Nat.le_of_lt hlt)
      rw [hz, Nat.zero_mul] at hgap
      exact absurd hgap (Nat.not_lt_zero pm1)
    | inr h => exact h
  have hsub : (pn - pm1) * (n - 1) + pm1 * (n - 1) = pn * (n - 1) := by
    rw [← Nat.add_mul, Nat.sub_add_cancel hle]
  have hleft : pm1 * n = pm1 * (n - 1) + pm1 := by
    calc
      pm1 * n = pm1 * ((n - 1) + 1) := by rw [hnm]
      _ = pm1 * (n - 1) + pm1 * 1 := Nat.mul_add pm1 (n - 1) 1
      _ = pm1 * (n - 1) + pm1 := by rw [Nat.mul_one]
  rw [hleft, ← hsub, Nat.add_comm ((pn - pm1) * (n - 1)) (pm1 * (n - 1))]
  exact Nat.add_lt_add_left hgap (pm1 * (n - 1))

theorem erdos_prachar_next_equiv (pn pp1 n : Nat)
    (hgap : pn < (pp1 - pn) * n) :
    pn * (n + 1) < pp1 * n := by
  have hle : pn ≤ pp1 := by
    cases Nat.lt_or_ge pp1 pn with
    | inl hlt =>
      have hz : pp1 - pn = 0 := Nat.sub_eq_zero_of_le (Nat.le_of_lt hlt)
      rw [hz, Nat.zero_mul] at hgap
      exact absurd hgap (Nat.not_lt_zero pn)
    | inr h => exact h
  have hsub : (pp1 - pn) * n + pn * n = pp1 * n := by
    rw [← Nat.add_mul, Nat.sub_add_cancel hle]
  have hleft : pn * (n + 1) = pn * n + pn := by
    rw [Nat.mul_add, Nat.mul_one]
  rw [hleft, ← hsub, Nat.add_comm ((pp1 - pn) * n) (pn * n)]
  exact Nat.add_lt_add_left hgap (pn * n)

theorem erdos_prachar_ratio_trans (a b c d e f : Nat)
    (hb : 0 < b) (_hd : 0 < d) (hf : 0 < f)
    (h1 : a * d < c * b) (h2 : c * f < e * d) :
    a * f < e * b := by
  have m1 : (a * f) * d < (c * b) * f := by
    calc
      (a * f) * d = (a * d) * f := by rw [Nat.mul_assoc, Nat.mul_comm f d, ← Nat.mul_assoc]
      _ < (c * b) * f := Nat.mul_lt_mul_of_pos_right h1 hf
  have m2 : (c * b) * f < (e * d) * b := by
    calc
      (c * b) * f = (c * f) * b := by rw [Nat.mul_assoc, Nat.mul_comm b f, ← Nat.mul_assoc]
      _ < (e * d) * b := Nat.mul_lt_mul_of_pos_right h2 hb
  have m12 : (a * f) * d < (e * b) * d := by
    have heq : (e * d) * b = (e * b) * d := by
      rw [Nat.mul_assoc, Nat.mul_comm d b, ← Nat.mul_assoc]
    rw [← heq]
    exact Nat.lt_trans m1 m2
  cases Nat.lt_or_ge (a * f) (e * b) with
  | inl hlt => exact hlt
  | inr hge =>
    exact absurd m12 (Nat.not_lt_of_le (Nat.mul_le_mul_right d hge))

theorem covering_union_upper (cov pi b X : Nat) (h : cov ≤ pi * b) :
    X - pi * b ≤ X - cov :=
  Nat.sub_le_sub_left h X

theorem sum_of_two_squares_2_5 : sumTwoSq 1 1 * sumTwoSq 1 2 = sumTwoSq 1 3 := by decide

theorem sum_of_two_squares_5_13 : sumTwoSq 1 2 * sumTwoSq 2 3 = sumTwoSq 4 7 := by decide

theorem sum_of_two_squares_3_excluded : ¬∃ u v : Nat, u * u + v * v = 3 := by
  rintro ⟨u, v, h⟩
  cases u with
  | zero =>
    cases v with
    | zero => simp at h
    | succ v1 =>
      cases v1 with
      | zero => simp at h
      | succ v2 =>
        have hv2 : 2 ≤ v2 + 2 := Nat.le_add_left 2 v2
        have hmul : 2 * 2 ≤ (v2 + 2) * (v2 + 2) := Nat.mul_le_mul hv2 hv2
        rw [Nat.zero_mul, Nat.zero_add] at h
        have h4 : 4 ≤ 3 := by
          have : 4 ≤ (v2 + 2) * (v2 + 2) := hmul
          rw [h] at this; exact this
        exact absurd h4 (by decide)
  | succ u1 =>
    cases u1 with
    | zero =>
      have hv : 1 + v * v = 3 := h
      cases v with
      | zero => simp at hv
      | succ v1 =>
        cases v1 with
        | zero => simp at hv
        | succ v2 =>
          have hv2 : 2 ≤ v2 + 2 := Nat.le_add_left 2 v2
          have hmul : 4 ≤ (v2 + 2) * (v2 + 2) := Nat.mul_le_mul hv2 hv2
          have h5 : 1 + 4 ≤ 1 + (v2 + 2) * (v2 + 2) := Nat.add_le_add_left hmul 1
          rw [hv] at h5
          exact absurd h5 (by decide)
    | succ u2 =>
      have hu2 : 2 ≤ u2 + 2 := Nat.le_add_left 2 u2
      have hmul : 4 ≤ (u2 + 2) * (u2 + 2) := Nat.mul_le_mul hu2 hu2
      have h5 : 4 ≤ (u2 + 2) * (u2 + 2) + v * v := Nat.le_trans hmul (Nat.le_add_right _ _)
      rw [h] at h5
      exact absurd h5 (by decide)

theorem crt_product_divisibility (k q m : Nat) (h : q ∣ m) :
    q ∣ k * m := Nat.dvd_trans h (Nat.dvd_mul_left m k)

theorem crt_affine_mod_witness (a n b q : Nat) (hq : q ∣ a * n + b) (k m : Nat) (hm : q ∣ m) :
    q ∣ a * (n + k * m) + b := by
  have heq : a * (n + k * m) + b = (a * n + b) + a * (k * m) := by
    rw [Nat.mul_add, Nat.add_assoc (a * n) (a * (k * m)) b, Nat.add_comm (a * (k * m)) b,
        ← Nat.add_assoc (a * n) b (a * (k * m))]
  rw [heq]
  exact Nat.dvd_add hq (Nat.dvd_trans (crt_product_divisibility k q m hm) (Nat.dvd_mul_left (k * m) a))

theorem sieve_weight_square_nonneg (z : Int) :
    0 ≤ z * z := by
  cases Int.le_total 0 z with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 ≤ -z := by
      have hs : 0 ≤ 0 - z := Int.sub_nonneg.mpr h
      rw [Int.zero_sub] at hs; exact hs
    have heq : (-z) * (-z) = z * z := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [← heq]; exact Int.mul_nonneg hn hn

theorem dekkm_ratio_gt_one_fourth : 4 * 390 > 449 := by decide

theorem dekkm_ratio_lt_one : (390 : Nat) < 449 := by decide

theorem adjacent_mobius_cancel_pair (x : Int) : x + (-x) = 0 := Int.add_right_neg x

theorem finite_complement_size_lower (X pi b : Nat) (h : X ≤ pi * b) :
    X - pi * b = 0 := Nat.sub_eq_zero_of_le h

theorem linear_form_primitive_gcd_one (a b : Nat) (h : Nat.gcd a b = 1) :
    0 < Nat.gcd a b := by rw [h]; decide

theorem consecutive_translate_interval_card (H : Nat) :
    H - 0 = H := Nat.sub_zero H

theorem ruzsa_interval_half_split (n : Nat) :
    n ≤ 2 * n := by
  rw [Nat.two_mul]; exact Nat.le_add_right n n

theorem erdos_prachar_example_3_5_7 :
    3 * 3 < 5 * 2 ∧ 5 * 4 < 7 * 3 := by decide

theorem erdos_prachar_example_13_17_19 :
    13 * 7 < 17 * 6 ∧ ¬(17 * 8 < 19 * 7) := by decide

theorem odd_prime_sum_two_squares_cong (k : Nat) :
    (4 * k + 1) % 4 = 1 := by
  rw [Nat.add_mod, Nat.mul_mod_right, Nat.zero_add, Nat.mod_mod]

end AlmostAdditiveComplements
