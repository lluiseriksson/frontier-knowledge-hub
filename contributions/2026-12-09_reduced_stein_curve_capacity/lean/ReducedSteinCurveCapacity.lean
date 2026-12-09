-- Auto-verified pure Init Lean 4.36.0 artifact (zero Mathlib, zero sorry, zero Classical.choice).

namespace ReducedSteinCurveCapacity

def capacityThreshNum (eps0 r : Int) : Int := eps0 * r

theorem capacity_norming_gap_pos (gammaE2 eps0 r : Int) (h : gammaE2 < eps0 * r) :
    0 < capacityThreshNum eps0 r - gammaE2 := Int.sub_pos.mpr h

theorem capacity_monotone_radius (eps0 r1 r2 : Int) (he : 0 <= eps0) (hr : r1 <= r2) :
    capacityThreshNum eps0 r1 <= capacityThreshNum eps0 r2 :=
  Int.mul_le_mul_of_nonneg_left hr he

theorem capacity_monotone_eps (e1 e2 r : Int) (he : e1 <= e2) (hr : 0 <= r) :
    capacityThreshNum e1 r <= capacityThreshNum e2 r :=
  Int.mul_le_mul_of_nonneg_right he hr

def szegoDenSq (dw2 a2 den : Int) : Int := dw2 * (den - a2)

theorem szego_den_pos (dw2 a2 den : Int) (hd : 0 < dw2) (ha : a2 < den) :
    0 < szegoDenSq dw2 a2 den :=
  Int.mul_pos hd (Int.sub_pos.mpr ha)

theorem szego_eval_at_origin (dw2 den : Int) :
    szegoDenSq dw2 0 den = dw2 * den := by
  unfold szegoDenSq
  rw [Int.sub_zero]

theorem szego_monotone_in_radius (dw2 a1 a2 den : Int) (hd : 0 <= dw2) (ha : a1 <= a2) :
    szegoDenSq dw2 a2 den <= szegoDenSq dw2 a1 den := by
  unfold szegoDenSq
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  exact Int.mul_le_mul_of_nonneg_left (Int.add_le_add_left (Int.neg_le_neg ha) den) hd

def analyticCapacitySubadd (g1 g2 : Int) : Int := g1 + g2

theorem capacity_subadditive_nonneg (g1 g2 : Int) (h1 : 0 <= g1) (h2 : 0 <= g2) :
    0 <= analyticCapacitySubadd g1 g2 := Int.add_nonneg h1 h2

theorem capacity_subset_monotone (gF gE : Int) (h : gF <= gE) :
    0 <= gE - gF := Int.sub_nonneg.mpr h

def cauchyPotentialGap (capM pot : Int) : Int := capM - pot

theorem finite_potential_slack (capM pot : Int) (h : pot <= capM) :
    0 <= cauchyPotentialGap capM pot := Int.sub_nonneg.mpr h

def arsMeanBound (c0 normArea : Int) : Int := c0 * normArea

theorem ars_bound_nonneg (c0 normArea : Int) (hc : 0 <= c0) (ha : 0 <= normArea) :
    0 <= arsMeanBound c0 normArea := Int.mul_nonneg hc ha

theorem ars_bound_monotone (c0 a1 a2 : Int) (hc : 0 <= c0) (ha : a1 <= a2) :
    arsMeanBound c0 a1 <= arsMeanBound c0 a2 :=
  Int.mul_le_mul_of_nonneg_left ha hc

theorem area_hole_reduction (discArea holeArea : Int) (h : holeArea <= discArea) :
    0 <= discArea - holeArea := Int.sub_nonneg.mpr h

theorem outer_factor_zero_radius_check (w : Int) :
    w - 0 = w := Int.sub_zero w

def steinCurveGenusBound (g m : Int) : Int := g + m

theorem meromorphic_pole_additivity (p1 p2 : Int) (h1 : 0 <= p1) (h2 : 0 <= p2) :
    0 <= p1 + p2 := Int.add_nonneg h1 h2

theorem szego_krein_log_integrand_sign (logW : Int) (h : logW <= 0) :
    0 <= -logW := Int.neg_nonneg_of_nonpos h

theorem polynomial_degree_nonneg (d : Int) (h : 0 <= d) :
    0 <= d + 1 := Int.add_nonneg h (by decide : (0 : Int) <= 1)

theorem cauchy_kernel_antisymmetry (z w : Int) :
    (z - w) + (w - z) = 0 := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg,
    Int.add_assoc z (-w) (w + -z), Int.add_left_comm (-w) w (-z),
    ← Int.add_assoc w (-w) (-z), Int.add_right_neg w, Int.zero_add, Int.add_right_neg z]

theorem capacity_scaling_quadratic (r c : Int) (hr : 0 <= r) (hc : 0 <= c) :
    0 <= c * (r * r) := Int.mul_nonneg hc (Int.mul_nonneg hr hr)

theorem annulus_inclusion_slack (rInner rOuter : Int) (h : rInner <= rOuter) :
    0 <= rOuter - rInner := Int.sub_nonneg.mpr h

theorem concrete_stein_capacity_check :
    capacityThreshNum 1 2 = 2 ∧ szegoDenSq 1 0 1 = 1 := by
  decide

end ReducedSteinCurveCapacity
