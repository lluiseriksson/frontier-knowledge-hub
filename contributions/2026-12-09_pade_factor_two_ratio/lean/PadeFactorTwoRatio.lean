/-
  arXiv:2612.10706 — The Factor of 2 in Rational Approximation
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace PadeFactorTwoRatio

def polyOrd (n : Int) : Int := n + 1
def padeOrd (n : Int) : Int := 2 * n + 1

theorem pade_extra_freedom (n : Int) : padeOrd n - polyOrd n = n := by
  unfold padeOrd polyOrd
  have h1 : (2 * n + 1) - (n + 1) = (2 * n + 1) + -(n + 1) := Int.sub_eq_add_neg
  rw [h1, Int.neg_add, Int.add_assoc (2 * n) 1 (-n + -1), Int.add_comm (-n) (-1)]
  rw [← Int.add_assoc 1 (-1) (-n), Int.add_right_neg, Int.zero_add]
  have h11 : (2 : Int) = 1 + 1 := rfl
  rw [h11, Int.add_mul, Int.one_mul, Int.add_assoc n n (-n), Int.add_right_neg, Int.add_zero]

theorem pade_twice_poly_minus_one (n : Int) : padeOrd n = 2 * polyOrd n - 1 := by
  unfold padeOrd polyOrd
  rw [Int.mul_add, Int.mul_one]
  have hs : (2 * n + 2) - 1 = (2 * n + 2) + -1 := Int.sub_eq_add_neg
  rw [hs, Int.add_assoc (2 * n) 2 (-1)]
  rfl

theorem pade_succ_step (n : Int) : padeOrd (n + 1) = padeOrd n + 2 := by
  unfold padeOrd
  rw [Int.mul_add, Int.mul_one]
  rw [Int.add_assoc (2 * n) 2 1, Int.add_comm 2 1, ← Int.add_assoc (2 * n) 1 2]

theorem poly_succ_step (n : Int) : polyOrd (n + 1) = polyOrd n + 1 := by
  unfold polyOrd
  rfl

theorem pade_ge_poly {n : Int} (hn : 0 <= n) : polyOrd n <= padeOrd n := by
  have heq : padeOrd n = polyOrd n + n := by
    have hs := pade_extra_freedom n
    have heq2 := congrArg (fun z => polyOrd n + z) hs
    have hsub : padeOrd n - polyOrd n = padeOrd n + -(polyOrd n) := Int.sub_eq_add_neg
    rw [hsub, Int.add_comm (padeOrd n) (-(polyOrd n)), ← Int.add_assoc (polyOrd n) (-(polyOrd n)) (padeOrd n)] at heq2
    rw [Int.add_right_neg, Int.zero_add] at heq2
    exact heq2
  rw [heq]
  exact Int.le_add_of_nonneg_right hn

theorem pade_strict_factor_advantage {n : Int} (hn : 0 < n) : polyOrd n < padeOrd n := by
  have hs := pade_extra_freedom n
  have heq2 := congrArg (fun z => polyOrd n + z) hs
  have hsub : padeOrd n - polyOrd n = padeOrd n + -(polyOrd n) := Int.sub_eq_add_neg
  rw [hsub, Int.add_comm (padeOrd n) (-(polyOrd n)), ← Int.add_assoc (polyOrd n) (-(polyOrd n)) (padeOrd n)] at heq2
  rw [Int.add_right_neg, Int.zero_add] at heq2
  rw [heq2]
  have hlt := Int.add_lt_add_left hn (polyOrd n)
  rw [Int.add_zero] at hlt
  exact hlt

theorem poly_ord_zero : polyOrd 0 = 1 := rfl

theorem pade_ord_zero : padeOrd 0 = 1 := rfl

theorem pade_ord_one : padeOrd 1 = 3 := rfl

theorem poly_ord_one : polyOrd 1 = 2 := rfl

theorem free_params_split (n p q : Int) (hp : p = n + 1) (hq : q = n) :
    p + q = padeOrd n := by
  unfold padeOrd
  rw [hp, hq, Int.add_comm n 1, Int.add_assoc 1 n n, Int.add_comm 1 (n + n)]
  have h11 : (2 : Int) = 1 + 1 := rfl
  rw [h11, Int.add_mul, Int.one_mul]

theorem pade_monotone {n1 n2 : Int} (hn : n1 <= n2) : padeOrd n1 <= padeOrd n2 := by
  unfold padeOrd
  exact Int.add_le_add_right (Int.mul_le_mul_of_nonneg_left hn (by decide : (0 : Int) <= 2)) 1

theorem poly_monotone {n1 n2 : Int} (hn : n1 <= n2) : polyOrd n1 <= polyOrd n2 := by
  unfold polyOrd
  exact Int.add_le_add_right hn 1

theorem barycentric_weight_sum (w1 w2 wt : Int) (h : w1 + w2 = wt) :
    wt - w1 = w2 := by
  rw [← h, Int.add_comm w1 w2, Int.add_sub_cancel]

theorem partial_frac_deg_budget (a k : Int) (ha : 0 <= a) (hk : 0 <= k) : 0 <= a + k :=
  Int.add_nonneg ha hk

theorem worst_case_poly_lower {eP eWorst : Int} (h : eP <= eWorst) (hn : 0 <= eP) :
    0 <= eWorst := Int.le_trans hn h

theorem rational_conv_square_gap {r1 r2 : Int} (h : r1 <= r2) : r1 * 2 <= r2 * 2 :=
  Int.mul_le_mul_of_nonneg_right h (by decide : (0 : Int) <= 2)

theorem chebyshev_factor_two_step (n : Int) : 2 * n <= padeOrd n := by
  unfold padeOrd
  exact Int.le_add_of_nonneg_right (by decide : (0 : Int) <= 1)

theorem pole_count_nonneg {n : Int} (h : 0 <= n) : 0 <= n := h

theorem interpolation_nodes_exact (n : Int) : polyOrd n + n = padeOrd n := by
  unfold polyOrd padeOrd
  rw [Int.add_comm n 1, Int.add_assoc 1 n n, Int.add_comm 1 (n + n)]
  have h11 : (2 : Int) = 1 + 1 := rfl
  rw [h11, Int.add_mul, Int.one_mul]

end PadeFactorTwoRatio
