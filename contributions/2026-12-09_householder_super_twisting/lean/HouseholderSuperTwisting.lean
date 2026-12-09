-- Auto-verified pure Init Lean 4.36.0 artifact (zero Mathlib, zero sorry, zero Classical.choice).

namespace HouseholderSuperTwisting

def householderQuadNum (uu x : Int) : Int := uu * x - 2 * x

theorem householder_involution_1d (u : Int) :
    (u * u - 2 * (u * u)) * (u * u - 2 * (u * u)) = (u * u) * (u * u) := by
  have hdiff : u * u - 2 * (u * u) = -(u * u) := by
    rw [Int.two_mul (u * u), Int.sub_eq_add_neg, Int.neg_add,
      ← Int.add_assoc (u * u) (-(u * u)) (-(u * u)), Int.add_right_neg, Int.zero_add]
  rw [hdiff, Int.neg_mul_neg]

theorem householder_norm_sq_nonneg (u1 u2 u3 : Int) :
    0 <= u1 * u1 + u2 * u2 + u3 * u3 := by
  have sq_nonneg : ∀ t : Int, 0 <= t * t := by
    intro t
    cases Int.le_total 0 t with
    | inl h => exact Int.mul_nonneg h h
    | inr h =>
        have hn : 0 <= -t := Int.neg_nonneg_of_nonpos h
        have hsq : (-t) * (-t) = t * t := Int.neg_mul_neg t t
        rw [← hsq]
        exact Int.mul_nonneg hn hn
  exact Int.add_nonneg (Int.add_nonneg (sq_nonneg u1) (sq_nonneg u2)) (sq_nonneg u3)

theorem householder_symmetric_entry (uu ui uj : Int) :
    uu * 1 - 2 * ui * uj = uu * 1 - 2 * uj * ui := by
  rw [Int.mul_assoc 2 ui uj, Int.mul_comm ui uj, ← Int.mul_assoc 2 uj ui]

def staGainNum (alpha r : Int) : Int := 1 + alpha * r

theorem sta_gain_strict_gt_alpha (alpha r : Int) :
    alpha * r < staGainNum alpha r := by
  have hs : 0 < staGainNum alpha r - alpha * r := by
    unfold staGainNum
    rw [Int.add_comm 1 (alpha * r), Int.sub_eq_add_neg,
      Int.add_assoc (alpha * r) 1 (-(alpha * r)), Int.add_comm 1 (-(alpha * r)),
      ← Int.add_assoc (alpha * r) (-(alpha * r)) 1, Int.add_right_neg, Int.zero_add]
    decide
  exact Int.sub_pos.mp hs

theorem sta_gain_pos (alpha r : Int) (ha : 0 <= alpha) (hr : 0 < r) :
    0 < staGainNum alpha r :=
  Int.lt_of_le_of_lt (Int.mul_nonneg ha (Int.le_of_lt hr)) (sta_gain_strict_gt_alpha alpha r)

theorem sta_gain_sq_strict (alpha r : Int) (ha : 0 <= alpha) (hr : 0 < r) :
    (alpha * r) * (alpha * r) < staGainNum alpha r * staGainNum alpha r := by
  have h0 : 0 <= alpha * r := Int.mul_nonneg ha (Int.le_of_lt hr)
  have hlt := sta_gain_strict_gt_alpha alpha r
  have hg : 0 < staGainNum alpha r := sta_gain_pos alpha r ha hr
  have m1 := Int.mul_le_mul_of_nonneg_right (Int.le_of_lt hlt) h0
  have m2 := Int.mul_lt_mul_of_pos_left hlt hg
  exact Int.lt_of_le_of_lt m1 m2

def polytopicHull (lam h1 h2 den : Int) : Int := lam * h1 + (den - lam) * h2

theorem polytopic_between_vertices (lam h1 h2 den : Int)
    (hl0 : 0 <= lam) (hld : lam <= den) (hh : h1 <= h2) :
    den * h1 <= polytopicHull lam h1 h2 den ∧ polytopicHull lam h1 h2 den <= den * h2 := by
  unfold polytopicHull
  have hd0 : 0 <= den - lam := Int.sub_nonneg.mpr hld
  constructor
  · have m := Int.mul_le_mul_of_nonneg_left hh hd0
    have a := Int.add_le_add_left m (lam * h1)
    rw [← Int.add_mul lam (den - lam) h1, Int.add_comm lam (den - lam), Int.sub_add_cancel] at a
    exact a
  · have m := Int.mul_le_mul_of_nonneg_left hh hl0
    have a := Int.add_le_add_right m ((den - lam) * h2)
    rw [← Int.add_mul lam (den - lam) h2, Int.add_comm lam (den - lam), Int.sub_add_cancel] at a
    exact a

theorem polytopic_vertex_left (h1 h2 den : Int) :
    polytopicHull den h1 h2 den = den * h1 := by
  unfold polytopicHull
  rw [Int.sub_self, Int.zero_mul, Int.add_zero]

theorem polytopic_vertex_right (h1 h2 den : Int) :
    polytopicHull 0 h1 h2 den = den * h2 := by
  unfold polytopicHull
  rw [Int.zero_mul, Int.zero_add, Int.sub_zero]

def perturbationMargin (delta dotf : Int) : Int := delta - dotf

theorem perturbation_margin_nonneg (delta dotf : Int) (h : dotf <= delta) :
    0 <= perturbationMargin delta dotf := Int.sub_nonneg.mpr h

def etaRateCoeff (alpha r : Int) : Int := r + 2 * alpha * r * r

theorem eta_rate_pos (alpha r : Int) (ha : 0 <= alpha) (hr : 0 < r) :
    0 < etaRateCoeff alpha r := by
  unfold etaRateCoeff
  have h2 : 0 <= 2 * alpha * r * r :=
    Int.mul_nonneg (Int.mul_nonneg (Int.mul_nonneg (by decide : (0 : Int) <= 2) ha) (Int.le_of_lt hr)) (Int.le_of_lt hr)
  have ha2 := Int.add_lt_add_right hr (2 * alpha * r * r)
  rw [Int.zero_add] at ha2
  exact Int.lt_of_le_of_lt h2 ha2

theorem householder_reflection_cancels (a b : Int) :
    (a - 2 * b) + 2 * b = a := Int.sub_add_cancel a (2 * b)

theorem lmi_diag_trace_additive (a1 a2 b1 b2 : Int) :
    (a1 + b1) + (a2 + b2) = (a1 + a2) + (b1 + b2) := by
  simp only [Int.add_assoc, Int.add_left_comm]

theorem super_twisting_gain_monotone (a1 a2 r : Int) (hr : 0 <= r) (ha : a1 <= a2) :
    staGainNum a1 r <= staGainNum a2 r := by
  unfold staGainNum
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_right ha hr) 1

theorem kl_zero_gain_reduces (k1 k2 : Int) :
    k1 + 0 * k2 = k1 := by
  rw [Int.zero_mul, Int.add_zero]

def lyapunovPPos (p x : Int) : Int := p * (x * x)

theorem lyapunov_quadratic_nonneg (p x : Int) (hp : 0 <= p) :
    0 <= lyapunovPPos p x := by
  unfold lyapunovPPos
  cases Int.le_total 0 x with
  | inl h => exact Int.mul_nonneg hp (Int.mul_nonneg h h)
  | inr h =>
      have hn : 0 <= -x := Int.neg_nonneg_of_nonpos h
      have hsq : (-x) * (-x) = x * x := Int.neg_mul_neg x x
      rw [← hsq]
      exact Int.mul_nonneg hp (Int.mul_nonneg hn hn)

theorem polytopic_simplex_shift (l1 l2 s : Int) (h : l1 + l2 = s) :
    (l1 + l2) - s = 0 := by
  rw [h, Int.sub_self]

theorem householder_zero_vector_fixed (uu : Int) :
    householderQuadNum uu 0 = 0 := by
  unfold householderQuadNum
  rw [Int.mul_zero, Int.mul_zero, Int.sub_self]

theorem eta_rate_nonneg (alpha r : Int) (ha : 0 <= alpha) (hr : 0 <= r) :
    0 <= etaRateCoeff alpha r := by
  unfold etaRateCoeff
  exact Int.add_nonneg hr (Int.mul_nonneg (Int.mul_nonneg (Int.mul_nonneg (by decide : (0 : Int) <= 2) ha) hr) hr)

theorem concrete_householder_sta_check :
    staGainNum 1 2 = 3 ∧ polytopicHull 1 2 5 3 = 12 := by
  decide

end HouseholderSuperTwisting
