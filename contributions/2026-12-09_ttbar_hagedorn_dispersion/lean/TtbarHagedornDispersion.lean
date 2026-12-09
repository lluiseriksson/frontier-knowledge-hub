/-
  arXiv:2612.10700 — Exploring Exotic UV Completions via TTbar Perturbations
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace TtbarHagedornDispersion

def massShellGap (e p : Int) : Int := e * e - p * p

private theorem swap_mid (x y z w : Int) : (x + y) + (z + w) = (x + z) + (y + w) := by
  rw [Int.add_assoc x y (z + w), Int.add_comm y (z + w), Int.add_assoc z w y, Int.add_comm w y]
  rw [← Int.add_assoc x z (y + w)]

private theorem sq_nonneg (x : Int) : 0 <= x * x := by
  rcases Int.le_total 0 x with hx | hx
  · exact Int.mul_nonneg hx hx
  · have hn : 0 <= -x := Int.neg_nonneg.mpr hx
    have heq : x * x = (-x) * (-x) := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [heq]
    exact Int.mul_nonneg hn hn

theorem diff_of_squares_factor (e p : Int) :
    massShellGap e p = (e - p) * (e + p) := by
  unfold massShellGap
  rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.mul_comm p e]
  have hs1 : (e * e + e * p) - (e * p + p * p) = (e * e + e * p) + -(e * p + p * p) := Int.sub_eq_add_neg
  have hs2 : e * e - p * p = e * e + -(p * p) := Int.sub_eq_add_neg
  rw [hs1, hs2, Int.neg_add, Int.add_assoc (e * e) (e * p) (-(e * p) + -(p * p))]
  rw [← Int.add_assoc (e * p) (-(e * p)) (-(p * p)), Int.add_right_neg, Int.zero_add]

theorem boost_param_identity (a b : Int) :
    (a + b) * (a + b) - (a - b) * (a - b) = 4 * (a * b) := by
  have h1 : (a + b) * (a + b) = (a * a + b * b) + 2 * (a * b) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.add_comm (b * a) (b * b), swap_mid, Int.mul_comm b a]
    have h11 : (2 : Int) = 1 + 1 := rfl
    rw [h11, Int.add_mul, Int.one_mul]
  have h2 : (a - b) * (a - b) = (a * a + b * b) - 2 * (a * b) := by
    have hs : a - b = a + -b := Int.sub_eq_add_neg
    have hbb : (-b) * (-b) = b * b := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [hs, Int.add_mul, Int.mul_add, Int.mul_add, hbb, Int.neg_mul b a, Int.mul_neg a b]
    rw [Int.mul_comm b a, Int.add_comm (-(a * b)) (b * b), swap_mid]
    have h11 : (2 : Int) = 1 + 1 := rfl
    have heq2 : -(a * b) + -(a * b) = -(2 * (a * b)) := by
      rw [h11, Int.add_mul, Int.one_mul, Int.neg_add]
    rw [heq2]
    exact (Int.sub_eq_add_neg).symm
  rw [h1, h2]
  have hs1 : (a * a + b * b + 2 * (a * b)) - (a * a + b * b - 2 * (a * b)) =
      (a * a + b * b + 2 * (a * b)) + -(a * a + b * b + -(2 * (a * b))) := by
    have ha : a * a + b * b - 2 * (a * b) = a * a + b * b + -(2 * (a * b)) := Int.sub_eq_add_neg
    have hb : (a * a + b * b + 2 * (a * b)) - (a * a + b * b - 2 * (a * b)) =
        (a * a + b * b + 2 * (a * b)) + -(a * a + b * b - 2 * (a * b)) := Int.sub_eq_add_neg
    rw [hb, ha]
  rw [hs1, Int.neg_add, Int.neg_neg]
  rw [Int.add_comm (a * a + b * b) (2 * (a * b))]
  rw [Int.add_assoc (2 * (a * b)) (a * a + b * b) (-(a * a + b * b) + 2 * (a * b))]
  rw [← Int.add_assoc (a * a + b * b) (-(a * a + b * b)) (2 * (a * b)), Int.add_right_neg, Int.zero_add]
  have h4 : (4 : Int) = 2 + 2 := rfl
  rw [h4, Int.add_mul]

theorem mass_shell_nonneg_from_abs {e p : Int} (h1 : p <= e) (h2 : -p <= e) :
    0 <= massShellGap e p := by
  rw [diff_of_squares_factor]
  have ha : 0 <= e - p := Int.sub_nonneg.mpr h1
  have hb : 0 <= e + p := by
    have hadd := Int.add_le_add_right h2 p
    rw [Int.add_left_neg] at hadd
    exact hadd
  exact Int.mul_nonneg ha hb

theorem mass_shell_zero_chiral (e : Int) : massShellGap e e = 0 := by
  unfold massShellGap
  exact Int.sub_self (e * e)

theorem mass_shell_parity (e p : Int) : massShellGap (-e) (-p) = massShellGap e p := by
  unfold massShellGap
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg, Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem mass_shell_scale (c e p : Int) :
    massShellGap (c * e) (c * p) = (c * c) * massShellGap e p := by
  unfold massShellGap
  have hm (u v : Int) : (u * v) * (u * v) = (u * u) * (v * v) := by
    rw [Int.mul_assoc u v (u * v), Int.mul_comm v (u * v), Int.mul_assoc u v v]
    rw [← Int.mul_assoc u u (v * v)]
  rw [hm c e, hm c p, ← Int.mul_sub]

theorem hagedorn_margin_nonneg {r rc : Int} (h : rc <= r) : 0 <= r - rc :=
  Int.sub_nonneg.mpr h

theorem hagedorn_temp_margin {tc t : Int} (h : t <= tc) : 0 <= tc - t :=
  Int.sub_nonneg.mpr h

theorem hagedorn_branch_sum (rc eps : Int) : (rc + eps) - rc = eps := by
  rw [Int.add_comm rc eps, Int.add_sub_cancel]

theorem casimir_energy_nonpos {c : Int} (hc : 0 <= c) : -c <= 0 :=
  Int.neg_nonpos_of_nonneg hc

theorem casimir_monotone_drop {e1 e2 : Int} (h : e1 <= e2) : -e2 <= -e1 :=
  Int.neg_le_neg h

theorem ttbar_flow_monotone {e1 e2 lam : Int} (h : e1 <= e2) (hl : 0 <= lam) :
    e1 * lam <= e2 * lam := Int.mul_le_mul_of_nonneg_right h hl

theorem uv_central_charge_pos {c1 c2 : Int} (h1 : 0 < c1) (h2 : 0 <= c2) : 0 < c1 + c2 := by
  have ha := Int.add_lt_add_right h1 c2
  rw [Int.zero_add] at ha
  exact Int.lt_of_le_of_lt h2 ha

theorem massive_branch_energy_ge_mass {e m : Int} (hm : 0 <= m) (h : m <= e) : 0 <= e :=
  Int.le_trans hm h

theorem rap_hyperbolic_even_cosh (x : Int) : ((-x) * (-x) + 1) = x * x + 1 := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem rap_hyperbolic_odd_sinh (x : Int) : ((-x) * (-x) - 1) = x * x - 1 := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem free_energy_shift_linear (f df t : Int) : (f + df * t) - f = df * t := by
  rw [Int.add_comm f (df * t), Int.add_sub_cancel]

theorem mass_sq_nonneg (m : Int) : 0 <= m * m := sq_nonneg m

theorem branch_cut_gap_nonneg {a b : Int} (h : a <= b) : 0 <= b - a :=
  Int.sub_nonneg.mpr h

theorem ttbar_dispersion_chain {m1 m2 g : Int} (h1 : m1 <= m2) (h2 : m2 <= g) :
    m1 <= g := Int.le_trans h1 h2

end TtbarHagedornDispersion
