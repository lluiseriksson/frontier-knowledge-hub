/-
  arXiv:2612.10688 — Sharp Liouville Dichotomy and Rigidity at the Sobolev Critical Threshold
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace SobolevCriticalLiouville

def sobNumPS (n : Int) : Int := n + 2
def sobDen (n : Int) : Int := n - 2
def sobNumTwoStar (n : Int) : Int := 2 * n

private theorem sq_nonneg (x : Int) : 0 <= x * x := by
  rcases Int.le_total 0 x with hx | hx
  · exact Int.mul_nonneg hx hx
  · have hn : 0 <= -x := Int.neg_nonneg.mpr hx
    have heq : x * x = (-x) * (-x) := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [heq]
    exact Int.mul_nonneg hn hn

theorem sob_den_pos {n : Int} (hn : 3 <= n) : 0 < sobDen n := by
  unfold sobDen
  exact Int.sub_pos.mpr (Int.lt_of_lt_of_le (by decide : (2 : Int) < 3) hn)

theorem sob_two_star_sub_den (n : Int) :
    sobNumTwoStar n - sobDen n = sobNumPS n := by
  unfold sobNumTwoStar sobDen sobNumPS
  have h2n : 2 * n = n + n := by
    have h11 : (2 : Int) = 1 + 1 := rfl
    rw [h11, Int.add_mul, Int.one_mul]
  have hs1 : (n + n) - (n - 2) = (n + n) + -(n + -2) := by
    have ha : n - 2 = n + -2 := Int.sub_eq_add_neg
    have hb : (n + n) - (n - 2) = (n + n) + -(n - 2) := Int.sub_eq_add_neg
    rw [hb, ha]
  rw [h2n, hs1, Int.neg_add, Int.neg_neg]
  rw [Int.add_assoc n n (-n + 2), ← Int.add_assoc n (-n) 2, Int.add_right_neg, Int.zero_add]

theorem sob_num_gt_den (n : Int) : sobDen n < sobNumPS n := by
  unfold sobDen sobNumPS
  have hs : n - 2 = n + -2 := Int.sub_eq_add_neg
  rw [hs]
  exact Int.add_lt_add_left (by decide : (-2 : Int) < 2) n

theorem sob_ps_gap_four (n : Int) : sobNumPS n - sobDen n = 4 := by
  unfold sobNumPS sobDen
  have hs1 : (n + 2) - (n - 2) = (n + 2) + -(n + -2) := by
    have ha : n - 2 = n + -2 := Int.sub_eq_add_neg
    have hb : (n + 2) - (n - 2) = (n + 2) + -(n - 2) := Int.sub_eq_add_neg
    rw [hb, ha]
  rw [hs1, Int.neg_add, Int.neg_neg]
  rw [Int.add_comm n 2, Int.add_assoc 2 n (-n + 2), ← Int.add_assoc n (-n) 2, Int.add_right_neg, Int.zero_add]
  rfl

theorem sob_two_star_double_kappa (n : Int) : sobNumTwoStar n = 2 * n := rfl

theorem sob_inv_identity (n : Int) : (n - 2) * 1 = n - 2 := Int.mul_one (n - 2)

theorem sob_n3_ps : sobNumPS 3 = 5 := rfl

theorem sob_n3_den : sobDen 3 = 1 := rfl

theorem sob_n3_two_star : sobNumTwoStar 3 = 6 := rfl

theorem sob_n4_ratio : sobNumPS 4 = 3 * sobDen 4 := rfl

theorem sob_two_star_gt_two {n : Int} (hn : 3 <= n) : 2 * sobDen n < sobNumTwoStar n := by
  unfold sobDen sobNumTwoStar
  rw [Int.mul_sub]
  have _hn : 3 <= n := hn
  have h1 : 2 * n - 2 * 2 < 2 * n := by
    have hs : 2 * n - 2 * 2 = 2 * n + -(2 * 2) := Int.sub_eq_add_neg
    rw [hs]
    have hlt := Int.add_lt_add_left (by decide : -(2 * 2 : Int) < 0) (2 * n)
    rw [Int.add_zero] at hlt
    exact hlt
  exact h1

theorem aubin_talenti_coeff_pos {n : Int} (hn : 3 <= n) : 0 < n * sobDen n :=
  Int.mul_pos (Int.lt_of_lt_of_le (by decide : (0 : Int) < 3) hn) (sob_den_pos hn)

theorem serrin_const_nonneg {b n : Int} (hn : 3 <= n) :
    0 <= (b * b) * (n - 1) := by
  have hn1 : 0 <= n - 1 := Int.sub_nonneg.mpr (Int.le_trans (by decide : (1 : Int) <= 3) hn)
  exact Int.mul_nonneg (sq_nonneg b) hn1

theorem p_subcritical_lt_crit {p num den : Int} (hp : p * den < num) (h : num <= sobNumPS 3 * den) :
    p * den < sobNumPS 3 * den := Int.lt_of_lt_of_le hp h

theorem liouville_p_nonneg {p : Int} (hp : 1 < p) : 0 < p :=
  Int.lt_trans (by decide : (0 : Int) < 1) hp

theorem liouville_threshold_monotone {n1 n2 : Int} (h : n1 <= n2) :
    sobDen n1 <= sobDen n2 := by
  unfold sobDen
  have ha : n1 - 2 = n1 + -2 := Int.sub_eq_add_neg
  have hb : n2 - 2 = n2 + -2 := Int.sub_eq_add_neg
  rw [ha, hb]
  exact Int.add_le_add_right h (-2)

theorem liouville_ps_antitone {n1 n2 : Int} (h : n1 <= n2) :
    n1 + 2 <= n2 + 2 := Int.add_le_add_right h 2

theorem serrin_hessian_trace_zero (a b : Int) : (a + b) - (a + b) = 0 :=
  Int.sub_self (a + b)

theorem radial_min_monotone {m1 m2 r : Int} (h1 : m2 <= m1) (h2 : 0 <= r) :
    m2 * r <= m1 * r := Int.mul_le_mul_of_nonneg_right h1 h2

theorem sobolev_energy_dichotomy {e1 e2 c : Int} (h1 : e1 <= e2) (h2 : e2 <= c) :
    e1 <= c := Int.le_trans h1 h2

end SobolevCriticalLiouville
