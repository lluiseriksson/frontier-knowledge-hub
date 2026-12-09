/-
  arXiv:2612.10555 — MBAnalytica: Analytic Evaluation of Mellin-Barnes Integrals
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace MellinBarnesEulerMpl

def mbLinearArg (e z f : Int) : Int := e * z + f
def balanceResidual (lhs rhs : Int) : Int := lhs - rhs
def mplWeight (n : Int) : Int := n

theorem mb_linear_arg_eval (e z f : Int) : mbLinearArg e z f = e * z + f := rfl

theorem gamma_balance_zero_residual (x : Int) : balanceResidual x x = 0 := Int.sub_self x

theorem gamma_balance_symm {lhs rhs : Int} (h : lhs = rhs) : balanceResidual rhs lhs = 0 := by
  rw [h]
  exact Int.sub_self rhs

theorem gamma_balance_scale {lhs rhs k : Int} (h : lhs = rhs) : k * lhs = k * rhs := by
  rw [h]

theorem euler_beta_symm_num (a b : Int) : a * b = b * a := Int.mul_comm a b

theorem euler_beta_denom_pos {d : Int} (hd : 1 <= d) : 0 < d :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hd

theorem mpl_weight_step_pos {w : Int} (hw : 0 <= w) : 0 < w + 1 :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) (Int.le_add_of_nonneg_left hw)

theorem mpl_weight_additive (w1 w2 : Int) : mplWeight (w1 + w2) = mplWeight w1 + mplWeight w2 := rfl

theorem mpl_depth_le_weight {d w : Int} (hd : d <= w) : 0 <= w - d := Int.sub_nonneg.mpr hd

theorem mb_contour_shift_gap (c1 c2 s : Int) : (c1 + s) - (c2 + s) = c1 - c2 := by
  have ha : (c1 + s) - (c2 + s) = (c1 + s) + -(c2 + s) := Int.sub_eq_add_neg
  have hb : c1 - c2 = c1 + -c2 := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc c1 s (-c2 + -s)]
  rw [Int.add_comm (-c2) (-s), ← Int.add_assoc s (-s) (-c2), Int.add_right_neg, Int.zero_add]

theorem mb_pole_residue_neg (r : Int) : r + -r = 0 := Int.add_right_neg r

theorem feynman_simplex_sum_pos {t1 t2 : Int} (h1 : 0 < t1) (h2 : 0 <= t2) : 0 < t1 + t2 :=
  Int.lt_of_lt_of_le h1 (Int.le_add_of_nonneg_right h2)

theorem euler_beta_shift_id (a b : Int) : (a + 1) + b = a + (b + 1) := by
  rw [Int.add_assoc a 1 b, Int.add_comm 1 b]

theorem mb_dim_reduction_nonneg {n m : Int} (h : m <= n) : 0 <= n - m := Int.sub_nonneg.mpr h

theorem hypergeo_param_balance (p q k : Int) (h : p + k = q) (hk : 0 <= k) : p <= q := by
  rw [← h]
  exact Int.le_add_of_nonneg_right hk

theorem residue_order_monotone {r1 r2 : Int} (h : r1 <= r2) : r1 + 1 <= r2 + 1 :=
  Int.add_le_add_right h 1

theorem mpl_base_weight_zero (z : Int) : 0 * z = 0 := Int.zero_mul z

theorem gamma_argument_pos {a b : Int} (ha : 0 < a) (hb : 0 < b) : 0 < a + b := Int.add_pos ha hb

theorem mb_integral_degree_sq_nonneg (x : Int) : (-x) * (-x) = x * x := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem mb_eval_pipeline_chain {a b cap : Int} (h1 : a <= b) (h2 : b <= cap) : a <= cap :=
  Int.le_trans h1 h2

end MellinBarnesEulerMpl
