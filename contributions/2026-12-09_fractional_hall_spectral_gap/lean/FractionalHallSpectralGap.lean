/-
  arXiv:2612.10740 — Fractional Hall Spectral Gap Variance & Charge Additivity Laws
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace FractionalHallSpectralGap

def varNum2 (p1 p2 a1 a2 : Int) : Int :=
  (p1 + p2) * (p1 * (a1 * a1) + p2 * (a2 * a2)) - (p1 * a1 + p2 * a2) * (p1 * a1 + p2 * a2)
def gapBound (delta var : Int) : Int := delta * var
def charge3 (q1 q2 q3 : Int) : Int := q1 + q2 + q3
def siteActive (b1 b2 : Int) : Int := if _ : b1 = b2 then 0 else 1

private theorem sq_nonneg_int (x : Int) : 0 <= x * x := by
  rcases Int.le_total 0 x with h | h
  · exact Int.mul_nonneg h h
  · have hn : 0 <= -x := Int.neg_nonneg.mpr h
    have hm : 0 <= (-x) * (-x) := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hm
    exact hm

private theorem pair_swap (a b c d : Int) : (a * b) * (c * d) = (a * c) * (b * d) := by
  rw [Int.mul_assoc a b (c * d), Int.mul_assoc a c (b * d)]
  have h : b * (c * d) = c * (b * d) := by
    rw [← Int.mul_assoc b c d, Int.mul_comm b c, Int.mul_assoc c b d]
  rw [h]

theorem var_num2_lagrange (p1 p2 a1 a2 : Int) :
    varNum2 p1 p2 a1 a2 = (p1 * p2) * ((a1 - a2) * (a1 - a2)) := by
  unfold varNum2
  rw [Int.add_mul p1 p2, Int.mul_add p1 (p1 * (a1 * a1)), Int.mul_add p2 (p1 * (a1 * a1))]
  have t1 : p1 * (p1 * (a1 * a1)) = (p1 * a1) * (p1 * a1) := by
    rw [← Int.mul_assoc p1 p1 (a1 * a1)]; exact pair_swap p1 p1 a1 a1
  have t2 : p2 * (p2 * (a2 * a2)) = (p2 * a2) * (p2 * a2) := by
    rw [← Int.mul_assoc p2 p2 (a2 * a2)]; exact pair_swap p2 p2 a2 a2
  have t12 : p1 * (p2 * (a2 * a2)) = (p1 * p2) * (a2 * a2) := (Int.mul_assoc p1 p2 (a2 * a2)).symm
  have t21 : p2 * (p1 * (a1 * a1)) = (p1 * p2) * (a1 * a1) := by
    rw [← Int.mul_assoc p2 p1 (a1 * a1), Int.mul_comm p2 p1]
  rw [t1, t2, t12, t21]
  have hd : (p1 * a1 + p2 * a2) * (p1 * a1 + p2 * a2) =
      ((p1 * a1) * (p1 * a1) + (p2 * a2) * (p2 * a2)) + 2 * ((p1 * p2) * (a1 * a2)) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm (p2 * a2) (p1 * a1)]
    have c1 : (p1 * a1) * (p2 * a2) = (p1 * p2) * (a1 * a2) := pair_swap p1 a1 p2 a2
    rw [c1]
    rw [Int.add_assoc ((p1 * a1) * (p1 * a1)) ((p1 * p2) * (a1 * a2)) ((p1 * p2) * (a1 * a2) + (p2 * a2) * (p2 * a2))]
    rw [← Int.add_assoc ((p1 * p2) * (a1 * a2)) ((p1 * p2) * (a1 * a2)) ((p2 * a2) * (p2 * a2))]
    rw [← Int.two_mul ((p1 * p2) * (a1 * a2))]
    rw [Int.add_comm ((p1 * a1) * (p1 * a1)) (2 * ((p1 * p2) * (a1 * a2)) + (p2 * a2) * (p2 * a2))]
    rw [Int.add_assoc (2 * ((p1 * p2) * (a1 * a2))) ((p2 * a2) * (p2 * a2)) ((p1 * a1) * (p1 * a1))]
    rw [Int.add_comm ((p2 * a2) * (p2 * a2)) ((p1 * a1) * (p1 * a1))]
    exact Int.add_comm (2 * ((p1 * p2) * (a1 * a2))) ((p1 * a1) * (p1 * a1) + (p2 * a2) * (p2 * a2))
  have hl :
      ((p1 * a1) * (p1 * a1) + (p1 * p2) * (a2 * a2)) + ((p1 * p2) * (a1 * a1) + (p2 * a2) * (p2 * a2)) =
      ((p1 * a1) * (p1 * a1) + (p2 * a2) * (p2 * a2)) + (p1 * p2) * (a1 * a1 + a2 * a2) := by
    rw [Int.mul_add (p1 * p2) (a1 * a1) (a2 * a2)]
    rw [Int.add_assoc ((p1 * a1) * (p1 * a1)) ((p1 * p2) * (a2 * a2)) ((p1 * p2) * (a1 * a1) + (p2 * a2) * (p2 * a2))]
    rw [Int.add_comm ((p1 * p2) * (a1 * a1)) ((p2 * a2) * (p2 * a2))]
    rw [← Int.add_assoc ((p1 * p2) * (a2 * a2)) ((p2 * a2) * (p2 * a2)) ((p1 * p2) * (a1 * a1))]
    rw [Int.add_comm ((p1 * p2) * (a2 * a2)) ((p2 * a2) * (p2 * a2))]
    rw [Int.add_assoc ((p2 * a2) * (p2 * a2)) ((p1 * p2) * (a2 * a2)) ((p1 * p2) * (a1 * a1))]
    rw [← Int.add_assoc ((p1 * a1) * (p1 * a1)) ((p2 * a2) * (p2 * a2)) ((p1 * p2) * (a2 * a2) + (p1 * p2) * (a1 * a1))]
    rw [Int.add_comm ((p1 * p2) * (a2 * a2)) ((p1 * p2) * (a1 * a1))]
  rw [hl, hd]
  have hcancel : ∀ z x y : Int, (z + x) - (z + y) = x - y := by
    intro z x y
    rw [Int.add_comm z x, Int.sub_eq_add_neg, Int.neg_add, Int.add_comm (-z) (-y)]
    rw [Int.add_assoc x z (-y + -z), Int.add_comm z (-y + -z), Int.add_assoc (-y) (-z) z]
    rw [Int.add_left_neg, Int.add_zero, ← Int.sub_eq_add_neg]
  rw [hcancel ((p1 * a1) * (p1 * a1) + (p2 * a2) * (p2 * a2))]
  rw [← Int.mul_assoc 2 (p1 * p2) (a1 * a2), Int.mul_comm 2 (p1 * p2), Int.mul_assoc (p1 * p2) 2 (a1 * a2)]
  rw [← Int.mul_sub (p1 * p2) (a1 * a1 + a2 * a2) (2 * (a1 * a2))]
  have hsq : (a1 - a2) * (a1 - a2) = (a1 * a1 + a2 * a2) - 2 * (a1 * a2) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm a2 a1, Int.two_mul (a1 * a2)]
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
    rw [Int.neg_add, Int.neg_neg]
    rw [Int.add_assoc (a1 * a1) (-(a1 * a2)) (-(a1 * a2) + a2 * a2), ← Int.add_assoc (-(a1 * a2)) (-(a1 * a2)) (a2 * a2)]
    rw [Int.add_comm (-(a1 * a2) + -(a1 * a2)) (a2 * a2), ← Int.add_assoc (a1 * a1) (a2 * a2) (-(a1 * a2) + -(a1 * a2))]
    have hn : -(a1 * a2) + -(a1 * a2) = -(a1 * a2 + a1 * a2) := (Int.neg_add).symm
    rw [hn]
  rw [hsq]

theorem var_num2_nonneg {p1 p2 : Int} (h1 : 0 <= p1) (h2 : 0 <= p2) (a1 a2 : Int) :
    0 <= varNum2 p1 p2 a1 a2 := by
  rw [var_num2_lagrange]
  exact Int.mul_nonneg (Int.mul_nonneg h1 h2) (sq_nonneg_int (a1 - a2))

theorem var_num2_zero_const (p1 p2 a : Int) : varNum2 p1 p2 a a = 0 := by
  rw [var_num2_lagrange, Int.sub_self, Int.zero_mul, Int.mul_zero]

theorem var_num2_symm (p1 p2 a1 a2 : Int) : varNum2 p1 p2 a1 a2 = varNum2 p2 p1 a2 a1 := by
  rw [var_num2_lagrange, var_num2_lagrange, Int.mul_comm p1 p2]
  have hs : a2 - a1 = -(a1 - a2) := (Int.neg_sub a1 a2).symm
  rw [hs, Int.neg_mul_neg]

theorem var_num2_shift (p1 p2 a1 a2 c : Int) :
    varNum2 p1 p2 (a1 + c) (a2 + c) = varNum2 p1 p2 a1 a2 := by
  rw [var_num2_lagrange, var_num2_lagrange]
  have hs : (a1 + c) - (a2 + c) = a1 - a2 := by
    rw [Int.sub_eq_add_neg, Int.neg_add, Int.add_comm (-a2) (-c)]
    rw [Int.add_assoc a1 c (-c + -a2), ← Int.add_assoc c (-c) (-a2), Int.add_right_neg, Int.zero_add]
    exact (Int.sub_eq_add_neg).symm
  rw [hs]

theorem var_num2_neg (p1 p2 a1 a2 : Int) : varNum2 p1 p2 (-a1) (-a2) = varNum2 p1 p2 a1 a2 := by
  rw [var_num2_lagrange, var_num2_lagrange]
  have hs : -a1 - -a2 = -(a1 - a2) := by
    rw [Int.sub_eq_add_neg, Int.neg_neg, Int.neg_sub, Int.sub_eq_add_neg, Int.add_comm a2 (-a1)]
  rw [hs, Int.neg_mul_neg]

theorem gap_bound_nonneg {delta var : Int} (hd : 0 <= delta) (hv : 0 <= var) :
    0 <= gapBound delta var :=
  Int.mul_nonneg hd hv

theorem gap_bound_monotone_delta {d1 d2 var : Int} (hd : d1 <= d2) (hv : 0 <= var) :
    gapBound d1 var <= gapBound d2 var :=
  Int.mul_le_mul_of_nonneg_right hd hv

theorem gap_bound_monotone_var {delta v1 v2 : Int} (hd : 0 <= delta) (hv : v1 <= v2) :
    gapBound delta v1 <= gapBound delta v2 :=
  Int.mul_le_mul_of_nonneg_left hv hd

theorem gap_bound_zero_var (delta : Int) : gapBound delta 0 = 0 := Int.mul_zero delta

theorem gap_bound_zero_gap (var : Int) : gapBound 0 var = 0 := Int.zero_mul var

theorem charge3_add (a1 a2 a3 b1 b2 b3 : Int) :
    charge3 (a1 + b1) (a2 + b2) (a3 + b3) = charge3 a1 a2 a3 + charge3 b1 b2 b3 := by
  unfold charge3
  have h1 : (a1 + b1) + (a2 + b2) = (a1 + a2) + (b1 + b2) := by
    rw [Int.add_assoc a1 b1 (a2 + b2), Int.add_comm b1 (a2 + b2), Int.add_assoc a2 b2 b1]
    rw [← Int.add_assoc a1 a2 (b2 + b1), Int.add_comm b2 b1]
  rw [h1, Int.add_assoc (a1 + a2) (b1 + b2) (a3 + b3), Int.add_comm (b1 + b2) (a3 + b3)]
  rw [Int.add_assoc a3 b3 (b1 + b2), ← Int.add_assoc (a1 + a2) a3 (b3 + (b1 + b2))]
  rw [Int.add_comm b3 (b1 + b2)]

theorem charge3_scale (k q1 q2 q3 : Int) :
    charge3 (k * q1) (k * q2) (k * q3) = k * charge3 q1 q2 q3 := by
  unfold charge3
  rw [← Int.mul_add, ← Int.mul_add]

theorem charge3_nonneg {q1 q2 q3 : Int} (h1 : 0 <= q1) (h2 : 0 <= q2) (h3 : 0 <= q3) :
    0 <= charge3 q1 q2 q3 :=
  Int.add_nonneg (Int.add_nonneg h1 h2) h3

theorem charge3_zero : charge3 0 0 0 = 0 := rfl

theorem site_active_diag (b : Int) : siteActive b b = 0 := by
  unfold siteActive
  rw [dite_eq_left rfl]

theorem site_active_ne {b1 b2 : Int} (h : b1 ≠ b2) : siteActive b1 b2 = 1 := by
  unfold siteActive
  rw [dite_eq_right h]

theorem site_active_symm (b1 b2 : Int) : siteActive b1 b2 = siteActive b2 b1 := by
  unfold siteActive
  by_cases h1 : b1 = b2
  · rw [dite_eq_left h1, dite_eq_left h1.symm]
  · have h2 : ¬ (b2 = b1) := fun e => h1 e.symm
    rw [dite_eq_right h1, dite_eq_right h2]

theorem site_active_bounds (b1 b2 : Int) : 0 <= siteActive b1 b2 /\ siteActive b1 b2 <= 1 := by
  unfold siteActive
  by_cases h : b1 = b2
  · rw [dite_eq_left h]; exact ⟨Int.le_refl 0, by decide⟩
  · rw [dite_eq_right h]; exact ⟨by decide, Int.le_refl 1⟩

theorem hall_chern_mul_sum (m c q1 q2 : Int) :
    m * c = q1 + q2 -> m * c - q1 = q2 := by
  intro h
  rw [h, Int.add_comm q1 q2, Int.add_sub_cancel]

end FractionalHallSpectralGap
