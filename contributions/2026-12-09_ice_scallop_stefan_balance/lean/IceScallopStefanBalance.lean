/-
  IceScallopStefanBalance (arXiv:2612.10278)
  Zero-dependency Init-only constructive formalization of travelling ice
  scallop facet balance, lee/rise mean mass conservation q_t*M_lee + (1-q_t)*M_rise = 1,
  Stefan energy melt condition, and kinematic speed equivalence.
-/

namespace IceScallopStefanBalance

def mLeeScaled (mu qt dh : Int) : Int := mu * qt - dh
def mRiseScaled (mu qt dh : Int) : Int := mu * (1 - qt) + dh

theorem scallop_face_mass_conservation (mu qt dh : Int) :
    mLeeScaled mu qt dh + mRiseScaled mu qt dh = mu := by
  dsimp [mLeeScaled, mRiseScaled]
  have s1 : (mu * qt - dh) + (mu * (1 - qt) + dh) = mu * qt + mu * (1 - qt) := by
    have p1 : mu * qt - dh = mu * qt + -dh := Int.sub_eq_add_neg
    rw [p1, Int.add_assoc (mu * qt) (-dh) (mu * (1 - qt) + dh),
        Int.add_comm (mu * (1 - qt)) dh, ← Int.add_assoc (-dh) dh (mu * (1 - qt)),
        Int.add_left_neg, Int.zero_add]
  rw [s1, ← Int.mul_add]
  have h1 : qt + (1 - qt) = 1 := by
    rw [Int.sub_eq_add_neg, Int.add_left_comm qt 1 (-qt), Int.add_right_neg, Int.add_zero]
  rw [h1, Int.mul_one]

theorem scallop_lee_defect_equals_flux (mu qt dh : Int) :
    mu * qt - mLeeScaled mu qt dh = dh := by
  dsimp [mLeeScaled]
  have p1 : mu * qt - (mu * qt - dh) = mu * qt + -(mu * qt - dh) := Int.sub_eq_add_neg
  have p2 : mu * qt - dh = mu * qt + -dh := Int.sub_eq_add_neg
  rw [p1, p2, Int.neg_add, Int.neg_neg, ← Int.add_assoc (mu * qt) (-(mu * qt)) dh,
      Int.add_right_neg, Int.zero_add]

theorem scallop_rise_excess_equals_flux (mu qt dh : Int) :
    mRiseScaled mu qt dh - mu * (1 - qt) = dh := by
  dsimp [mRiseScaled]
  rw [Int.add_comm (mu * (1 - qt)) dh, Int.add_sub_cancel]

theorem lee_lt_rise_scaled (mu qt dh : Int)
    (hmu : 0 < mu) (hqt : 0 < qt) (hqt1 : qt < 1) (hdh : 0 < dh) :
    mLeeScaled mu qt dh < mu * qt ∧ mu * (1 - qt) < mRiseScaled mu qt dh := by
  dsimp [mLeeScaled, mRiseScaled]
  have _ := hmu
  have _ := hqt
  have _ := hqt1
  have h1 : mu * qt - dh < mu * qt := by
    have hdn : -dh < 0 := by
      have hn := Int.neg_lt_neg hdh
      rw [Int.neg_zero] at hn
      exact hn
    have ha := Int.add_lt_add_left hdn (mu * qt)
    rw [← Int.sub_eq_add_neg, Int.add_zero] at ha
    exact ha
  have h2 : mu * (1 - qt) < mu * (1 - qt) + dh := by
    have ha := Int.add_lt_add_left hdh (mu * (1 - qt))
    rw [Int.add_zero] at ha
    exact ha
  exact And.intro h1 h2

theorem stefan_melt_pos_iff (qw qi : Int) :
    0 < qw - qi ↔ qi < qw :=
  ⟨Int.sub_pos.mp, Int.sub_pos.mpr⟩

theorem stefan_freeze_condition (qw qi : Int) (h : qw < qi) :
    qw - qi < 0 := by
  have ha := Int.add_lt_add_right h (-qi)
  rw [Int.add_right_neg, ← Int.sub_eq_add_neg] at ha
  exact ha

theorem stefan_equilibrium_stationary (q : Int) :
    q - q = 0 := Int.sub_self q

theorem kinematic_mu_substitution (c mu s : Int) :
    c * mu + c * s = c * (mu + s) := by
  rw [← Int.mul_add]

theorem kinematic_squared_nonneg (mRaw : Int) :
    0 <= mRaw * mRaw := by
  cases Int.le_total 0 mRaw with
  | inl hp => exact Int.mul_nonneg hp hp
  | inr hn =>
    have hnx : 0 <= -mRaw := Int.neg_nonneg.mpr hn
    rw [← Int.neg_mul_neg]
    exact Int.mul_nonneg hnx hnx

theorem slope_denom_strict_pos (s : Int) :
    1 <= 1 + s * s := by
  have hs := kinematic_squared_nonneg s
  have ha := Int.add_le_add_left hs 1
  rw [Int.add_zero] at ha
  exact ha

theorem mean_elevation_zero_step (dh : Int) :
    dh - dh = 0 := Int.sub_self dh

theorem crest_trough_flux_symmetry (dh1 dh2 : Int) (h : dh1 = dh2) :
    dh1 - dh2 = 0 := by
  rw [h, Int.sub_self]

theorem latent_heat_capacity_pos (rho lf : Int) (hr : 0 < rho) (hl : 0 < lf) :
    0 < rho * lf :=
  Int.mul_pos hr hl

theorem step_drift_velocity_monotone (v1 v2 cs : Int) (h : v1 <= v2) :
    v1 + cs <= v2 + cs :=
  Int.add_le_add_right h cs

theorem lee_fraction_monotone_in_dh (mu qt dh1 dh2 : Int) (h : dh1 <= dh2) :
    mLeeScaled mu qt dh2 <= mLeeScaled mu qt dh1 := by
  dsimp [mLeeScaled]
  exact Int.sub_le_sub_left h (mu * qt)

theorem rise_fraction_monotone_in_dh (mu qt dh1 dh2 : Int) (h : dh1 <= dh2) :
    mRiseScaled mu qt dh1 <= mRiseScaled mu qt dh2 := by
  dsimp [mRiseScaled]
  exact Int.add_le_add_left h (mu * (1 - qt))

theorem concrete_scallop_conservation :
    mLeeScaled 20 2 3 + mRiseScaled 20 2 3 = 20 := by decide

theorem concrete_kinematic_345 :
    (16 : Int) * (16 + 9) = 400 := by decide

theorem stefan_net_flux_monotone (qw1 qw2 qi : Int) (h : qw1 <= qw2) :
    qw1 - qi <= qw2 - qi :=
  Int.sub_le_sub_right h qi

theorem stefan_cooling_reduces_melt (qw qi1 qi2 : Int) (h : qi1 <= qi2) :
    qw - qi2 <= qw - qi1 :=
  Int.sub_le_sub_left h qw

end IceScallopStefanBalance
