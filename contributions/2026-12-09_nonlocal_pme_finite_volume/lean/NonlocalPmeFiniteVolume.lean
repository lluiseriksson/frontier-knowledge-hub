-- Auto-verified pure Init Lean 4.36.0 artifact (zero Mathlib, zero sorry, zero Classical.choice).

namespace NonlocalPmeFiniteVolume

def fvCellUpdate (rho fR fL : Int) : Int := rho - (fR - fL)

theorem conservative_mass_three_cells (r0 r1 r2 f01 f12 : Int) :
    fvCellUpdate r0 f01 0 + fvCellUpdate r1 f12 f01 + fvCellUpdate r2 0 f12 =
      r0 + r1 + r2 := by
  unfold fvCellUpdate
  rw [Int.sub_zero, Int.zero_sub]
  simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_assoc, Int.add_left_comm]
  rw [Int.add_left_neg f12, Int.add_zero, Int.add_right_neg f01, Int.add_zero]

theorem zero_flux_steady_state (rho f : Int) :
    fvCellUpdate rho f f = rho := by
  unfold fvCellUpdate
  rw [Int.sub_self, Int.sub_zero]

theorem fv_update_additive_rho (r1 r2 fR fL : Int) :
    fvCellUpdate (r1 + r2) fR fL = fvCellUpdate r1 fR fL + r2 := by
  unfold fvCellUpdate
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.add_assoc r1 r2 (-(fR + -fL)),
    Int.add_comm r2 (-(fR + -fL)), ← Int.add_assoc]
  have hsub : r1 + -(fR + -fL) = r1 - (fR + -fL) := Int.sub_eq_add_neg.symm
  rw [hsub]

theorem spectral_interpolation_between (s1 s2 theta den : Int)
    (hs : s1 <= s2) (ht0 : 0 <= theta) (htd : theta <= den) :
    den * s1 <= theta * s2 + (den - theta) * s1 ∧
      theta * s2 + (den - theta) * s1 <= den * s2 := by
  have hd0 : 0 <= den - theta := Int.sub_nonneg.mpr htd
  constructor
  · have hstep : theta * s1 <= theta * s2 := Int.mul_le_mul_of_nonneg_left hs ht0
    have ha := Int.add_le_add_right hstep ((den - theta) * s1)
    rw [← Int.add_mul theta (den - theta) s1, Int.add_comm theta (den - theta),
      Int.sub_add_cancel] at ha
    exact ha
  · have hstep : (den - theta) * s1 <= (den - theta) * s2 := Int.mul_le_mul_of_nonneg_left hs hd0
    have ha := Int.add_le_add_left hstep (theta * s2)
    rw [← Int.add_mul theta (den - theta) s2, Int.add_comm theta (den - theta),
      Int.sub_add_cancel] at ha
    exact ha

def hlsGap (d s : Int) : Int := d - 2 * s

theorem hls_dim_condition_pos (d s : Int) (h : 2 * s < d) :
    0 < hlsGap d s := Int.sub_pos.mpr h

def upwindFluxNum (mob pL pR : Int) : Int := mob * (pL - pR)

theorem flux_vanishes_flat_pressure (mob p : Int) :
    upwindFluxNum mob p p = 0 := by
  unfold upwindFluxNum
  rw [Int.sub_self, Int.mul_zero]

theorem flux_sign_matches_gradient (mob pL pR : Int) (hm : 0 <= mob) (hp : pR <= pL) :
    0 <= upwindFluxNum mob pL pR :=
  Int.mul_nonneg hm (Int.sub_nonneg.mpr hp)

theorem flux_antisymmetric (mob pL pR : Int) :
    upwindFluxNum mob pL pR = -(upwindFluxNum mob pR pL) := by
  unfold upwindFluxNum
  have hs : pL - pR = -(pR - pL) := by
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_comm]
  rw [hs, Int.mul_neg]

theorem cfl_step_nonneg_mass (rho fOut : Int) (h : fOut <= rho) :
    0 <= fvCellUpdate rho fOut 0 := by
  unfold fvCellUpdate
  rw [Int.sub_zero]
  exact Int.sub_nonneg.mpr h

theorem porous_mobility_monotone (m1 m2 pDiff : Int) (hm : m1 <= m2) (hp : 0 <= pDiff) :
    m1 * pDiff <= m2 * pDiff := Int.mul_le_mul_of_nonneg_right hm hp

def discreteL1Norm2 (a b : Int) : Int := a + b

theorem l1_mass_conservation_pair (a1 a2 f : Int) :
    (a1 - f) + (a2 + f) = a1 + a2 := by
  rw [Int.sub_eq_add_neg, Int.add_assoc a1 (-f) (a2 + f),
    Int.add_left_comm (-f) a2 f, Int.add_left_neg f, Int.add_zero]

theorem fractional_complement_order (s : Int) (h : 0 <= s) (hs : s <= 1) :
    0 <= 1 - s ∧ 1 - s <= 1 := by
  constructor
  · exact Int.sub_nonneg.mpr hs
  · rw [Int.sub_eq_add_neg]
    have ha := Int.add_le_add_left (Int.neg_nonpos_of_nonneg h) 1
    rw [Int.add_zero] at ha
    exact ha

def energyDissipationStep (eOld eNew : Int) : Int := eOld - eNew

theorem energy_nonincreasing_iff (eOld eNew : Int) (h : eNew <= eOld) :
    0 <= energyDissipationStep eOld eNew := Int.sub_nonneg.mpr h

theorem linfty_bound_preserved (r cap : Int) (h : r <= cap) :
    0 <= cap - r := Int.sub_nonneg.mpr h

theorem discrete_laplacian_zero_on_const (c : Int) :
    (c - c) + (c - c) = 0 := by
  rw [Int.sub_self, Int.add_zero]

theorem grid_mesh_h_positive_scale (n h : Int) (hn : 0 < n) (hh : 0 < h) :
    0 < n * h := Int.mul_pos hn hh

theorem hls_exponent_pos_denominator (d p s : Int) (h : 2 * s * p < d) :
    0 < d - 2 * s * p := Int.sub_pos.mpr h

theorem monotone_scheme_comp (u1 u2 v1 v2 : Int) (h1 : u1 <= v1) (h2 : u2 <= v2) :
    u1 + u2 <= v1 + v2 := Int.add_le_add h1 h2

theorem fv_total_mass_nonneg (r0 r1 r2 : Int) (h0 : 0 <= r0) (h1 : 0 <= r1) (h2 : 0 <= r2) :
    0 <= r0 + r1 + r2 := Int.add_nonneg (Int.add_nonneg h0 h1) h2

theorem concrete_fv_mass_conservation :
    fvCellUpdate 4 2 0 + fvCellUpdate 2 1 2 + fvCellUpdate 1 0 1 = 7 := by
  decide

end NonlocalPmeFiniteVolume
