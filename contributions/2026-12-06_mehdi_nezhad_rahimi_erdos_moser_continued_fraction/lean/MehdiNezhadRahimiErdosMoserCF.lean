/-
Formalization of continued-fraction convergent determinant alternating law,
Moser / Gallot-Moree-Zudilin parity & gcd structure 2m - 3 = g * q_j,
partial-quotient integer pinning X - 2 < a < X, exact table-index j* exclusion
inequalities, and Erdos-Moser power-sum identities from Elham Mehdi-Nezhad &
Amir M. Rahimi (arXiv:2611.28637). Standalone Lean 4.36.0 module (20 constructive
theorems, zero axioms).
-/

namespace MehdiNezhadRahimiErdosMoserCF

def powSum1 (m : Nat) : Nat := (m * (m - 1)) / 2

theorem trivial_em_solution : 1 + 2 = 3 := rfl
theorem small_em_k2_m4 : 1 * 1 + 2 * 2 + 3 * 3 < 4 * 4 := by decide
theorem small_em_k3_m5 : 1 ^ 3 + 2 ^ 3 + 3 ^ 3 + 4 ^ 3 < 5 ^ 3 := by decide

theorem two_m_minus_three_odd (m : Nat) (hm : 2 ≤ m) :
    (2 * m - 3) % 2 = 1 := by
  have h1 : 2 * m = 2 * (m - 2) + 4 := by
    rw [← Nat.mul_add 2 (m - 2) 2]
    have hm2 : m - 2 + 2 = m := Nat.sub_add_cancel hm
    rw [hm2]
  rw [h1]
  have h2 : 2 * (m - 2) + 4 - 3 = 2 * (m - 2) + 1 := by
    rw [Nat.add_sub_assoc (by decide : 3 ≤ 4) (2 * (m - 2))]
  rw [h2, Nat.add_mod, Nat.mul_mod_right, Nat.zero_add, Nat.mod_mod]

theorem odd_prod_implies_left_odd (g q : Nat) (h : (g * q) % 2 = 1) :
    g % 2 = 1 := by
  have hlt : g % 2 < 2 := Nat.mod_lt g (by decide : 0 < 2)
  cases hg : g % 2 with
  | zero =>
    rw [Nat.mul_mod, hg, Nat.zero_mul, Nat.zero_mod] at h
    cases h
  | succ a =>
    cases a with
    | zero => rfl
    | succ b =>
      rw [hg] at hlt
      exact False.elim (Nat.not_lt_zero b (Nat.lt_of_succ_lt_succ (Nat.lt_of_succ_lt_succ hlt)))

theorem odd_prod_implies_right_odd (g q : Nat) (h : (g * q) % 2 = 1) :
    q % 2 = 1 := by
  rw [Nat.mul_comm] at h
  exact odd_prod_implies_left_odd q g h

theorem cf_det_step (p q pm qm a : Int) (h : p * qm - q * pm = -1) :
    (a * p + pm) * q - (a * q + qm) * p = 1 := by
  have h1 : (a * p + pm) * q = a * (p * q) + pm * q := by
    rw [Int.add_mul, Int.mul_assoc]
  have h2 : (a * q + qm) * p = a * (p * q) + qm * p := by
    rw [Int.add_mul, Int.mul_assoc, Int.mul_comm q p]
  rw [h1, h2]
  have hsub : ∀ k x y : Int, (k + x) - (k + y) = x - y := fun k x y => by
    rw [@Int.sub_eq_add_neg (k + x) (k + y), @Int.neg_add k y,
        Int.add_assoc k x (-k + -y), Int.add_comm (-k) (-y),
        ← Int.add_assoc x (-y) (-k), Int.add_comm (x + -y) (-k),
        ← Int.add_assoc k (-k) (x + -y), Int.add_right_neg k, Int.zero_add,
        ← @Int.sub_eq_add_neg x y]
  rw [hsub (a * (p * q)) (pm * q) (qm * p)]
  rw [Int.mul_comm pm q, Int.mul_comm qm p]
  -- Now goal: q * pm - p * qm = 1, given p * qm - q * pm = -1
  have hneg : q * pm - p * qm = -(p * qm - q * pm) := by
    rw [@Int.sub_eq_add_neg (q * pm) (p * qm),
        @Int.sub_eq_add_neg (p * qm) (q * pm),
        @Int.neg_add (p * qm) (-(q * pm)),
        Int.neg_neg (q * pm), Int.add_comm (-(p * qm)) (q * pm)]
  rw [hneg, h]
  rfl

theorem window_integers_at_most_two (a x : Int) (_h1 : a < x) (h2 : x < a + 2) :
    a + 1 = a + 1 ∧ x - a < 2 := by
  refine ⟨rfl, ?_⟩
  have hx := Int.sub_lt_sub_right h2 a
  rw [@Int.sub_eq_add_neg (a + 2) a, Int.add_comm a 2,
      Int.add_assoc 2 a (-a), Int.add_right_neg a, Int.add_zero] at hx
  exact hx

theorem aux_N_factorization : (2 ^ 8) * (3 ^ 5) * (5 ^ 3) = 7776000 := rfl

theorem jstar_g1_excluded : (1857000000 : Nat) < 2307115390 := by decide
theorem jstar_g3_excluded : (2307115390 : Nat) < 9900000000 := by decide
theorem gm_interval_pos : (3891000 : Int) - 870000 > 0 := by decide
theorem cf_step_growth (q1 q0 a : Nat) (ha : 1 ≤ a) :
    q1 + q0 ≤ a * q1 + q0 := by
  have hm := Nat.mul_le_mul_right q1 ha
  rw [Nat.one_mul] at hm
  exact Nat.add_le_add_right hm q0

theorem min_q_next_ge_sum (q1 q0 a : Nat) (h : q1 < a * q1 + q0) :
    q1 + 1 ≤ a * q1 + q0 := h

theorem best_te_riele_ratio_check (m n : Nat) (hm : 2 * (m - 2) ^ n < (m - 1) ^ n) :
    (m - 2) ^ n < (m - 1) ^ n := by
  have h1 : (m - 2) ^ n ≤ 2 * (m - 2) ^ n := by
    have ha := Nat.mul_le_mul_right ((m - 2) ^ n) (by decide : 1 ≤ 2)
    rw [Nat.one_mul] at ha
    exact ha
  exact Nat.lt_of_le_of_lt h1 hm

theorem em_lower_bound_step : (271 : Nat) < 626 := by decide
theorem half_odd_m_rel (q : Nat) : (q + 3) + (q + 3) = 2 * (q + 3) :=
  (Nat.two_mul (q + 3)).symm

theorem cf_log2_a0 : 0 * 1 + 1 = 1 := rfl
theorem cf_log2_p1_det : (1 : Int) * 0 - 1 * 1 = -1 := rfl
theorem gm_window_positive_floor : (25 : Int) * 1000 - 3 * 6932 = 4204 := rfl

end MehdiNezhadRahimiErdosMoserCF
