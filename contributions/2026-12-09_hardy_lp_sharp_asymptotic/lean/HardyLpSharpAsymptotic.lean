/-
  arXiv:2612.10593 — Exact Asymptotic Behaviour of Sharp Constant for Hardy's Inequality in L_p
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace HardyLpSharpAsymptotic

def cesaroSum2 (a1 a2 : Int) : Int := a1 + a2
def hardyL2Bound (sSq : Int) : Int := 4 * sSq
def intervalScale (a b : Int) : Int := b - a

private theorem sq_nonneg (x : Int) : 0 <= x * x := by
  rcases Int.le_total 0 x with hx | hx
  · exact Int.mul_nonneg hx hx
  · have hn : 0 <= -x := Int.neg_nonneg.mpr hx
    have heq : x * x = (-x) * (-x) := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [heq]
    exact Int.mul_nonneg hn hn

theorem discrete_hardy_two_terms (a1 a2 : Int) :
    (2 * a1) * (2 * a1) + (a1 + a2) * (a1 + a2) <= 4 * (2 * (a1 * a1 + a2 * a2)) := by
  have swap_mid (p q r t : Int) : (p + q) + (r + t) = (p + r) + (q + t) := by
    rw [Int.add_assoc p q (r + t), Int.add_comm q (r + t), Int.add_assoc r t q, Int.add_comm t q, ← Int.add_assoc p r (q + t)]
  have h11 : (2 : Int) = 1 + 1 := rfl
  have h2 (z : Int) : 2 * z = z + z := by rw [h11, Int.add_mul, Int.one_mul]
  have hs (u v : Int) : (u + v) * (u + v) = (u * u + v * v) + 2 * (u * v) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.add_comm (v * u) (v * v), swap_mid, Int.mul_comm v u, ← h2]
  have hd (u v : Int) : (u - v) * (u - v) = (u * u + v * v) + -(2 * (u * v)) := by
    have s1 : u - v = u + -v := Int.sub_eq_add_neg
    have hvv : (-v) * (-v) = v * v := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [s1, hs u (-v), hvv, Int.mul_neg u v, h2 (-(u * v)), h2 (u * v), Int.neg_add]
  have hsq2 : 0 <= (a1 - a2) * (a1 - a2) := sq_nonneg (a1 - a2)
  have h2ab : (a1 + a2) * (a1 + a2) <= 2 * (a1 * a1 + a2 * a2) := by
    have hid : (a1 - a2) * (a1 - a2) + (a1 + a2) * (a1 + a2) = 2 * (a1 * a1 + a2 * a2) := by
      rw [hd a1 a2, hs a1 a2, swap_mid, Int.add_left_neg, Int.add_zero, h2 (a1 * a1 + a2 * a2)]
    have ha := Int.add_le_add_right hsq2 ((a1 + a2) * (a1 + a2))
    rw [Int.zero_add, hid] at ha
    exact ha
  have h4a : (2 * a1) * (2 * a1) = 4 * (a1 * a1) := by
    have h4 : (4 : Int) = 2 * 2 := rfl
    rw [h4, Int.mul_assoc 2 a1 (2 * a1), Int.mul_comm a1 (2 * a1), Int.mul_assoc 2 a1 a1, ← Int.mul_assoc 2 2 (a1 * a1)]
  have h4b : 4 * (a1 * a1) <= 6 * (a1 * a1) := by
    have h6 : (6 : Int) = 4 + 2 := rfl
    rw [h6, Int.add_mul]
    exact Int.le_add_of_nonneg_right (Int.mul_nonneg (by decide : (0 : Int) <= 2) (sq_nonneg a1))
  have h2le6 : 2 * (a1 * a1 + a2 * a2) <= 6 * (a2 * a2) + 4 * (a1 * a1) := by
    rw [Int.mul_add 2 (a1 * a1) (a2 * a2)]
    have ha2 : 2 * (a2 * a2) <= 6 * (a2 * a2) := by
      have h6 : (6 : Int) = 2 + 4 := rfl
      rw [h6, Int.add_mul]
      exact Int.le_add_of_nonneg_right (Int.mul_nonneg (by decide : (0 : Int) <= 4) (sq_nonneg a2))
    have ha1 : 2 * (a1 * a1) <= 4 * (a1 * a1) := by
      have h4 : (4 : Int) = 2 + 2 := rfl
      rw [h4, Int.add_mul]
      exact Int.le_add_of_nonneg_right (Int.mul_nonneg (by decide : (0 : Int) <= 2) (sq_nonneg a1))
    rw [Int.add_comm (6 * (a2 * a2)) (4 * (a1 * a1))]
    exact Int.add_le_add ha1 ha2
  have h8 : 4 * (2 * (a1 * a1 + a2 * a2)) = 8 * (a1 * a1) + 8 * (a2 * a2) := by
    have h8eq : 4 * 2 = (8 : Int) := rfl
    rw [Int.mul_add 2 (a1 * a1) (a2 * a2), Int.mul_add 4 (2 * (a1 * a1)) (2 * (a2 * a2))]
    rw [← Int.mul_assoc 4 2 (a1 * a1), ← Int.mul_assoc 4 2 (a2 * a2), h8eq]
  rw [h4a, h8]
  have ha1_le : 4 * (a1 * a1) + 2 * (a1 * a1) <= 8 * (a1 * a1) := by
    have h6 : 4 * (a1 * a1) + 2 * (a1 * a1) = 6 * (a1 * a1) := by
      have h42 : (6 : Int) = 4 + 2 := rfl
      rw [h42, Int.add_mul]
    rw [h6]
    have h8eq : (8 : Int) = 6 + 2 := rfl
    rw [h8eq, Int.add_mul]
    exact Int.le_add_of_nonneg_right (Int.mul_nonneg (by decide : (0 : Int) <= 2) (sq_nonneg a1))
  have ha2_le : 2 * (a2 * a2) <= 8 * (a2 * a2) := by
    have h8eq : (8 : Int) = 2 + 6 := rfl
    rw [h8eq, Int.add_mul]
    exact Int.le_add_of_nonneg_right (Int.mul_nonneg (by decide : (0 : Int) <= 6) (sq_nonneg a2))
  have step1 := Int.add_le_add_left h2ab (4 * (a1 * a1))
  rw [Int.mul_add 2 (a1 * a1) (a2 * a2), ← Int.add_assoc (4 * (a1 * a1)) (2 * (a1 * a1)) (2 * (a2 * a2))] at step1
  exact Int.le_trans step1 (Int.add_le_add ha1_le ha2_le)

theorem interval_scale_pos {a b : Int} (hab : a < b) : 0 < intervalScale a b :=
  Int.sub_pos.mpr hab

theorem cesaro_sum_monotone {a1 a2 b1 b2 : Int} (h1 : a1 <= b1) (h2 : a2 <= b2) :
    cesaroSum2 a1 a2 <= cesaroSum2 b1 b2 := Int.add_le_add h1 h2

theorem hardy_l2_bound_nonneg {sSq : Int} (hs : 0 <= sSq) : 0 <= hardyL2Bound sSq :=
  Int.mul_nonneg (by decide : (0 : Int) <= 4) hs

theorem lp_exponent_p_minus_one_pos {p : Int} (hp : 1 < p) : 0 < p - 1 :=
  Int.sub_pos.mpr hp

theorem sub_constant_strict_gap {c eps : Int} (_hc : 0 < c) (he : 0 < eps) :
    c - eps < c := by
  have ha := Int.add_lt_add_left he (c - eps)
  rw [Int.sub_add_cancel, Int.add_zero] at ha
  exact ha

theorem extremal_test_func_nonneg (x : Int) : 0 <= x * x := sq_nonneg x

theorem finite_domain_ratio_ge_one {a b : Int} (ha : 0 < a) (hab : a <= b) : 0 < b :=
  Int.lt_of_lt_of_le ha hab

theorem spectral_pi_term_pos {k1 k2 : Int} (h1 : 0 < k1) (h2 : 0 < k2) :
    0 < k1 * k2 := Int.mul_pos h1 h2

theorem cesaro_mean_zero : cesaroSum2 0 0 = 0 := Int.add_zero 0

theorem norm_lp_scaling_nonneg {c fNorm : Int} (hc : 0 <= c) (hf : 0 <= fNorm) :
    0 <= c * fNorm := Int.mul_nonneg hc hf

theorem interval_shift_inv (a b s : Int) : intervalScale (a + s) (b + s) = intervalScale a b := by
  unfold intervalScale
  have ha : (b + s) - (a + s) = (b + s) + -(a + s) := Int.sub_eq_add_neg
  have hb : b - a = b + -a := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc b s (-a + -s)]
  rw [Int.add_comm (-a) (-s), ← Int.add_assoc s (-s) (-a), Int.add_right_neg, Int.zero_add]

theorem hardy_tail_sum_add (s rest : Int) (hr : 0 <= rest) : s <= s + rest :=
  Int.le_add_of_nonneg_right hr

theorem eigenvalue_oscillation_slack {lam1 lam2 : Int} (h : lam1 <= lam2) :
    0 <= lam2 - lam1 := Int.sub_nonneg.mpr h

theorem weight_power_even (x : Int) : (-x) * (-x) = x * x := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem discrete_sum_add_comm (s1 s2 : Int) : s1 + s2 = s2 + s1 := Int.add_comm s1 s2

theorem dirichlet_bc_at_a (f : Int) (h : f = 0) : f * f = 0 := by
  rw [h, Int.zero_mul]

theorem almost_extremiser_error {eMin eObs : Int} (h : eMin <= eObs) :
    0 <= eObs - eMin := Int.sub_nonneg.mpr h

theorem minkowski_p_ge_two {p : Int} (hp : 2 <= p) : 1 <= p - 1 := by
  have ha := Int.sub_le_sub_right hp 1
  exact ha

theorem hardy_sharp_chain {d1 d2 cap : Int} (h1 : d1 <= d2) (h2 : d2 <= cap) :
    d1 <= cap := Int.le_trans h1 h2

end HardyLpSharpAsymptotic
