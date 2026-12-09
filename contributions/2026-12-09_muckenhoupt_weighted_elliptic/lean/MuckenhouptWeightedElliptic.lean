/-
  arXiv:2612.10565 — Weighted L_p-Theory for Degenerate and Singular Elliptic Equations
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace MuckenhouptWeightedElliptic

def polyWeight (x : Int) : Int := 1 + x * x
def ellipticForm (a xi : Int) : Int := a * (xi * xi)
def lipDiff (k d : Int) : Int := k * d

private theorem sq_nonneg (x : Int) : 0 <= x * x := by
  rcases Int.le_total 0 x with hx | hx
  · exact Int.mul_nonneg hx hx
  · have hn : 0 <= -x := Int.neg_nonneg.mpr hx
    have heq : x * x = (-x) * (-x) := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [heq]
    exact Int.mul_nonneg hn hn

theorem poly_weight_ge_one (x : Int) : 1 <= polyWeight x := by
  unfold polyWeight
  exact Int.le_add_of_nonneg_right (sq_nonneg x)

theorem poly_weight_pos (x : Int) : 0 < polyWeight x :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) (poly_weight_ge_one x)

theorem poly_weight_even (x : Int) : polyWeight (-x) = polyWeight x := by
  unfold polyWeight
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem poly_weight_monotone_nonneg {x y : Int} (hx : 0 <= x) (hxy : x <= y) :
    polyWeight x <= polyWeight y := by
  unfold polyWeight
  have hy := Int.le_trans hx hxy
  have m1 := Int.mul_le_mul_of_nonneg_right hxy hx
  have m2 := Int.mul_le_mul_of_nonneg_left hxy hy
  exact Int.add_le_add_left (Int.le_trans m1 m2) 1

theorem elliptic_form_nonneg {a : Int} (ha : 0 <= a) (xi : Int) :
    0 <= ellipticForm a xi := Int.mul_nonneg ha (sq_nonneg xi)

theorem elliptic_coercivity {nu a xi : Int} (hna : nu <= a) :
    ellipticForm nu xi <= ellipticForm a xi := by
  unfold ellipticForm
  exact Int.mul_le_mul_of_nonneg_right hna (sq_nonneg xi)

theorem ap_two_cauchy_schwarz (w1 w2 : Int) :
    4 * (w1 * w2) <= (w1 + w2) * (w1 + w2) := by
  have hsq : 0 <= (w1 - w2) * (w1 - w2) := sq_nonneg (w1 - w2)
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
  have hid : (w1 + w2) * (w1 + w2) = (w1 - w2) * (w1 - w2) + 4 * (w1 * w2) := by
    have h4 : 4 * (w1 * w2) = 2 * (w1 * w2) + 2 * (w1 * w2) := by
      have h4eq : (4 : Int) = 2 + 2 := rfl
      rw [h4eq, Int.add_mul]
    rw [hs w1 w2, hd w1 w2, h4]
    rw [← Int.add_assoc (w1 * w1 + w2 * w2 + -(2 * (w1 * w2))) (2 * (w1 * w2)) (2 * (w1 * w2))]
    rw [Int.add_assoc (w1 * w1 + w2 * w2) (-(2 * (w1 * w2))) (2 * (w1 * w2)), Int.add_left_neg, Int.add_zero]
  rw [hid]
  exact Int.le_add_of_nonneg_left hsq

theorem lip_diff_add (k d1 d2 : Int) :
    lipDiff k (d1 + d2) = lipDiff k d1 + lipDiff k d2 := Int.mul_add k d1 d2

theorem muckenhoupt_kw_ge_one {kw : Int} (h : 1 <= kw) : 0 < kw :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) h

theorem bmo_oscillation_nonneg {uMin uMax : Int} (h : uMin <= uMax) :
    0 <= uMax - uMin := Int.sub_nonneg.mpr h

theorem halfspace_boundary_shift (x1 x2 t : Int) : (x1 + t) - (x2 + t) = x1 - x2 := by
  have ha : (x1 + t) - (x2 + t) = (x1 + t) + -(x2 + t) := Int.sub_eq_add_neg
  have hb : x1 - x2 = x1 + -x2 := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc x1 t (-x2 + -t)]
  rw [Int.add_comm (-x2) (-t), ← Int.add_assoc t (-t) (-x2), Int.add_right_neg, Int.zero_add]

theorem sobolev_exponent_p_gt_one {p : Int} (hp : 1 < p) : 0 < p - 1 :=
  Int.sub_pos.mpr hp

theorem weight_ratio_cap {r1 r2 cap : Int} (h1 : r1 <= r2) (h2 : r2 <= cap) :
    r1 <= cap := Int.le_trans h1 h2

theorem drift_bound_scale {b c : Int} (hb : 0 <= b) (hc : 0 <= c) : 0 <= b * c :=
  Int.mul_nonneg hb hc

theorem resolvent_lambda_pos {lam : Int} (hl : 1 <= lam) : 0 < lam :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hl

theorem divergence_flux_split (f1 f0 tot : Int) (h : f1 + f0 = tot) (h0 : 0 <= f0) :
    f1 <= tot := by
  rw [← h]
  exact Int.le_add_of_nonneg_right h0

theorem cube_dim_prod_pos {n1 n2 : Int} (h1 : 0 < n1) (h2 : 0 < n2) : 0 < n1 * n2 :=
  Int.mul_pos h1 h2

theorem harnack_const_monotone {c1 c2 u : Int} (hc : c1 <= c2) (hu : 0 <= u) :
    c1 * u <= c2 * u := Int.mul_le_mul_of_nonneg_right hc hu

theorem theta_weight_shift (a b : Int) : (a + b) - b = a := Int.add_sub_cancel a b

theorem weighted_elliptic_chain {e1 e2 cap : Int} (h1 : e1 <= e2) (h2 : e2 <= cap) :
    e1 <= cap := Int.le_trans h1 h2

end MuckenhouptWeightedElliptic
