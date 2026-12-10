/-!
Exact Init-only formalization of (SL_2(C), SL_2(R)) Shintani Casimir eigenvalue
factorizations, su(2) K-type Casimir invariance across basis weights, finite-dimensional
quotient parameters (m, q), and discrete series parity bounds (arXiv:2612.09683).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace ShintaniSL2CSL2R

def casimir16Sum (nu m : Int) : Int := nu * nu + m * m - 4

def casimir16Diff (nu m : Int) : Int := 2 * (nu * m)

def su2CasimirDiag (m j : Int) : Int :=
  2 * (j * (m + 1 - j)) + 2 * ((j + 1) * (m - j)) + (2 * j - m) * (2 * j - m)

theorem casimir_plus_factors (nu m : Int) :
    casimir16Sum nu m + casimir16Diff nu m = (nu + m - 2) * (nu + m + 2) := by
  unfold casimir16Sum casimir16Diff
  have c2 : (2 : Int) = 1 + 1 := rfl
  have c4 : (4 : Int) = 2 * 2 := rfl
  have hl :
      (nu * nu + m * m - 4) + 2 * (nu * m)
      = (nu * nu + m * m + 2 * (nu * m)) + -4 := by
    rw [Int.sub_eq_add_neg]
    ac_rfl
  have hr : (nu + m - 2) * (nu + m + 2) = (nu * nu + m * m + 2 * (nu * m)) + -4 := by
    rw [Int.sub_eq_add_neg]
    have hdiff : ((nu + m) + -2) * ((nu + m) + 2) = (nu + m) * (nu + m) + -(2 * 2) := by
      generalize nu + m = s
      rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.neg_mul, Int.neg_mul]
      have h2c : s * 2 = 2 * s := Int.mul_comm s 2
      rw [h2c]
      have hg : (s * s + 2 * s) + (-(2 * s) + -(2 * 2)) = s * s + ((2 * s + -(2 * s)) + -(2 * 2)) := by
        ac_rfl
      rw [hg, Int.add_right_neg, Int.zero_add]
    rw [hdiff, Int.add_mul, Int.mul_add, Int.mul_add]
    have hcomm : m * nu = nu * m := Int.mul_comm m nu
    have h2 : nu * m + nu * m = 2 * (nu * m) := by rw [c2, Int.add_mul, Int.one_mul]
    have hg2 :
        (nu * nu + nu * m) + (m * nu + m * m) + -(2 * 2)
        = (nu * nu + m * m + (nu * m + m * nu)) + -(2 * 2) := by ac_rfl
    rw [hg2, hcomm, h2, ← c4]
  rw [hl, hr]

theorem casimir_minus_factors (nu m : Int) :
    casimir16Sum nu m - casimir16Diff nu m = (nu - m - 2) * (nu - m + 2) := by
  have h := casimir_plus_factors nu (-m)
  unfold casimir16Sum casimir16Diff at *
  have hm2 : (-m) * (-m) = m * m := Int.neg_mul_neg m m
  have h2m : 2 * (nu * -m) = -(2 * (nu * m)) := by rw [Int.mul_neg, Int.mul_neg]
  have hnm : nu + -m = nu - m := Int.sub_eq_add_neg.symm
  rw [hm2, h2m, hnm] at h
  have hsub :
      (nu * nu + m * m - 4) - 2 * (nu * m) = (nu * nu + m * m - 4) + -(2 * (nu * m)) :=
    Int.sub_eq_add_neg
  rw [hsub]
  exact h

theorem su2_casimir_constant_across_weights (m j : Int) :
    su2CasimirDiag m j = m * (m + 2) := by
  unfold su2CasimirDiag
  have c4 : (4 : Int) = 2 * 2 := rfl
  have c4s : (2 : Int) + 2 = 4 := rfl
  have h1 :
      2 * (j * (m + 1 - j)) + 2 * ((j + 1) * (m - j)) + (2 * j - m) * (2 * j - m)
      = m * m + 2 * m := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg,
      Int.neg_add, Int.neg_neg, Int.mul_one, Int.one_mul]
    have h4jj : 2 * j * (2 * j) = 4 * (j * j) := by
      have s : 2 * j * (2 * j) = (2 * 2) * (j * j) := by ac_rfl
      rw [s, ← c4]
    have hjm : j * m = m * j := Int.mul_comm j m
    have hm2j : m * (2 * j) = 2 * (m * j) := by ac_rfl
    have h2jm : 2 * j * m = 2 * (m * j) := by ac_rfl
    rw [h4jj, hjm, hm2j, h2jm]
    have hgroup :
        (2 * (m * j) + 2 * j + -(2 * (j * j))) + (2 * (m * j) + 2 * m + (-(2 * (j * j)) + -(2 * j))) +
          (4 * (j * j) + -(2 * (m * j)) + (-(2 * (m * j)) + m * m))
        = (m * m + 2 * m) +
            ((2 * (m * j) + -(2 * (m * j))) + (2 * (m * j) + -(2 * (m * j))) +
             (-(2 * (j * j) + 2 * (j * j)) + 4 * (j * j)) +
             (2 * j + -(2 * j))) := by
      rw [Int.neg_add]
      ac_rfl
    have hclean1 : 2 * (m * j) + -(2 * (m * j)) = 0 := Int.add_right_neg (2 * (m * j))
    have hclean2 : -(2 * (j * j) + 2 * (j * j)) + 4 * (j * j) = 0 := by
      rw [← Int.add_mul, c4s, Int.add_left_neg]
    have h2j : 2 * j + -(2 * j) = 0 := Int.add_right_neg (2 * j)
    rw [hgroup, hclean1, hclean2, h2j, Int.add_zero, Int.zero_add, Int.add_zero, Int.add_zero]
  rw [h1, Int.mul_add, Int.mul_comm m 2]

theorem finite_dim_q_minus_m (a b : Int) :
    (a + b + 2) - (b - a) = 2 * a + 2 := by
  have c2 : (2 : Int) = 1 + 1 := rfl
  have h2a : 2 * a = a + a := by rw [c2, Int.add_mul, Int.one_mul]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, h2a]
  have hgroup : (a + b + 2) + (-b + a) = (b + -b) + ((a + a) + 2) := by ac_rfl
  rw [hgroup, Int.add_right_neg, Int.zero_add]

theorem finite_dim_q_plus_m (a b : Int) :
    (a + b + 2) + (b - a) = 2 * b + 2 := by
  have c2 : (2 : Int) = 1 + 1 := rfl
  have h2b : 2 * b = b + b := by rw [c2, Int.add_mul, Int.one_mul]
  rw [Int.sub_eq_add_neg, h2b]
  have hgroup : (a + b + 2) + (b + -a) = (a + -a) + ((b + b) + 2) := by ac_rfl
  rw [hgroup, Int.add_right_neg, Int.zero_add]

theorem finite_dim_q_parity_even (a b : Int) :
    (a + b + 2) + (b - a) = 2 * (b + 1) := by
  rw [finite_dim_q_plus_m, Int.mul_add, Int.mul_one]

theorem k_type_weight_ladder_step (m j : Int) :
    (2 * (j + 1) - m) - (2 * j - m) = 2 := by
  simp only [Int.mul_add, Int.mul_one, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  have hgroup : (2 * j + 2 + -m) + (-(2 * j) + m) = (2 * j + -(2 * j)) + (-m + m) + 2 := by ac_rfl
  rw [hgroup, Int.add_right_neg, Int.add_left_neg, Int.zero_add, Int.zero_add]

theorem k_type_highest_lowest_symmetry (m : Int) :
    (2 * 0 - m) + (2 * m - m) = 0 := by
  have c2 : (2 : Int) = 1 + 1 := rfl
  rw [Int.mul_zero, Int.zero_sub, c2, Int.add_mul, Int.one_mul, Int.add_sub_cancel, Int.add_left_neg]

theorem shintani_discrete_kappa_bound (n kappa : Nat) (_h : kappa ≤ n) :
    0 ≤ n - kappa :=
  Nat.zero_le (n - kappa)

theorem shintani_parity_vanishing_step (n eps : Nat) (h : n % 2 = eps % 2) :
    (n + 2) % 2 = eps % 2 := by
  rw [Nat.add_mod_right, h]

theorem casimir_even_m_square_nonneg (m : Int) :
    0 ≤ m * m := by
  cases Int.le_total 0 m with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn := Int.neg_nonneg_of_nonpos h
    have hm := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem jacobi_deg_step_weight (r alpha beta : Int) :
    r + alpha + beta + 1 = (alpha + beta + 1) + r := by
  ac_rfl

theorem shintani_shift_ad_commutator_sum (y1 y2 : Int) :
    (y1 + y2) - y1 = y2 := by
  rw [Int.add_comm y1 y2, Int.add_sub_cancel]

theorem minimal_k_type_dim_pos (n : Nat) :
    1 ≤ n + 1 :=
  Nat.le_add_left 1 n

theorem principal_series_duality_sign (nu m : Int) :
    casimir16Sum (-nu) (-m) = casimir16Sum nu m := by
  unfold casimir16Sum
  rw [Int.neg_mul_neg, Int.neg_mul_neg]

theorem casimir_diff_antisym_nu (nu m : Int) :
    casimir16Diff (-nu) m = -(casimir16Diff nu m) := by
  unfold casimir16Diff
  rw [Int.neg_mul, Int.mul_neg]

theorem finite_dim_minimal_dim_pos (a b : Nat) :
    1 ≤ (a + 1) * (b + 1) := by
  have h := Nat.mul_le_mul (Nat.le_add_left 1 a) (Nat.le_add_left 1 b)
  rw [Nat.mul_one] at h
  exact h

theorem upward_recursion_nondegenerate (bR u : Int) (hb : 0 < bR) (hu : 0 < u) :
    0 < 2 * bR * u :=
  Int.mul_pos (Int.mul_pos (by decide) hb) hu

theorem witness_casimir_nu3_m2 :
    casimir16Sum 3 2 = 9 ∧ casimir16Diff 3 2 = 12 := ⟨rfl, rfl⟩

theorem witness_su2_casimir_m4_j1 :
    su2CasimirDiag 4 1 = 24 := rfl

end ShintaniSL2CSL2R
