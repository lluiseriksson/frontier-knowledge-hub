namespace BirchMurnaghanIronEos

/-- Eulerian compression shift `u = eta^2 - 1`. -/
def eulerStrain2 (etaSq : Int) : Int := etaSq - 1

/-- Scaled Birch-Murnaghan pressure factor `(eta7 - eta5) * (4 + 3 * (bp - 4) * u)`. -/
def bm3PressureScaled (eta5 etaSq bp : Int) : Int :=
  (eta5 * etaSq - eta5) * (4 + 3 * (bp - 4) * (etaSq - 1))

/-- Doubled double-counting potential `2 * Sigma_DC = uBar * (twoNd0 - 1)`. -/
def doubleCountPot2 (uBar twoNd0 : Int) : Int := uBar * (twoNd0 - 1)

/-- Gibbs enthalpy functional `F + P * V`. -/
def gibbsVal (f p v : Int) : Int := f + p * v

private theorem sq_nonneg (a : Int) : 0 <= a * a := by
  by_cases ha : 0 <= a
  · exact Int.mul_nonneg ha ha
  · have hneg : 0 <= -a := by
      have t := Int.neg_le_neg (Int.le_of_lt (Int.not_le.mp ha))
      rw [Int.neg_zero] at t
      exact t
    have hm : 0 <= (-a) * (-a) := Int.mul_nonneg hneg hneg
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem bm3_equilibrium_strain_zero : eulerStrain2 1 = 0 := rfl

theorem bm3_equilibrium_pressure_zero (bp : Int) :
    bm3PressureScaled 1 1 bp = 0 := by
  dsimp [bm3PressureScaled]
  exact Int.zero_mul _

theorem bm3_canonical_bp4_factor (eta5 etaSq : Int) :
    bm3PressureScaled eta5 etaSq 4 = (eta5 * etaSq - eta5) * 4 := by
  dsimp [bm3PressureScaled]
  rw [Int.zero_mul, Int.add_zero]

theorem bm3_compression_strain_pos {etaSq : Int} (h : 1 < etaSq) :
    0 < eulerStrain2 etaSq := Int.sub_pos.mpr h

theorem bm3_pressure_pos_compressed {eta5 etaSq bp : Int}
    (he5 : 0 < eta5) (hes : 1 < etaSq) (hbp : 4 <= bp) :
    0 < bm3PressureScaled eta5 etaSq bp := by
  dsimp [bm3PressureScaled]
  have h1 : 0 < eta5 * (etaSq - 1) := Int.mul_pos he5 (Int.sub_pos.mpr hes)
  rw [Int.mul_sub, Int.mul_one] at h1
  have h2a : 0 <= 3 * (bp - 4) := Int.mul_nonneg (by decide : (0 : Int) <= 3) (Int.sub_nonneg.mpr hbp)
  have h2b : 0 <= 3 * (bp - 4) * (etaSq - 1) := Int.mul_nonneg h2a (Int.sub_nonneg.mpr (Int.le_of_lt hes))
  have h2 : 0 < 4 + 3 * (bp - 4) * (etaSq - 1) :=
    Int.lt_of_lt_of_le (by decide : (0 : Int) < 4) (by
      have ha := Int.add_le_add_left h2b 4
      rw [Int.add_zero] at ha
      exact ha)
  exact Int.mul_pos h1 h2

theorem doubleCountPot2_half_filling (uBar : Int) :
    doubleCountPot2 uBar 1 = 0 := by
  dsimp [doubleCountPot2]
  exact Int.mul_zero uBar

theorem doubleCountPot2_nonneg {uBar twoNd0 : Int}
    (hu : 0 <= uBar) (hn : 1 <= twoNd0) :
    0 <= doubleCountPot2 uBar twoNd0 := by
  dsimp [doubleCountPot2]
  exact Int.mul_nonneg hu (Int.sub_nonneg.mpr hn)

theorem gibbs_pressure_work_nonneg {f p v : Int} (hp : 0 <= p) (hv : 0 <= v) :
    f <= gibbsVal f p v := by
  dsimp [gibbsVal]
  have ha := Int.add_le_add_left (Int.mul_nonneg hp hv) f
  rw [Int.add_zero] at ha
  exact ha

theorem helmholtz_total_add (fEl fPh : Int) : fEl + fPh = fPh + fEl :=
  Int.add_comm fEl fPh

theorem volume_comp_ordering {v v0 : Int} (hv : 0 < v) (hle : v <= v0) :
    0 <= v0 - v := by
  have _ := hv
  exact Int.sub_nonneg.mpr hle

theorem birches_prefactor_pos : (0 : Int) < 3 := by decide

theorem birches_free_energy_coeff_pos : (0 : Int) < 9 := by decide

theorem gutzwiller_ks_diff_self_zero (eDft : Int) : eDft - eDft = 0 := Int.sub_self eDft

theorem kpoint_weight_sq_nonneg (wk : Int) : 0 <= wk * wk := sq_nonneg wk

theorem spin_manifold_dim_pos : (0 : Nat) < 5 := by decide

theorem mantle_temp_nonneg {t tempS : Int} (ht : 0 <= t) (hs : 0 <= tempS) :
    0 <= t * tempS := Int.mul_nonneg ht hs

theorem expansion_factor_sq_identity (u : Int) :
    0 <= 3 * (u * u) := Int.mul_nonneg (by decide : (0 : Int) <= 3) (sq_nonneg u)

theorem lattice_k_bands_pos (nBand : Nat) (hb : 1 <= nBand) : 0 < nBand := hb

theorem eos_iso_compressibility_margin (bp : Int) : (bp - 4) + 4 = bp :=
  Int.sub_add_cancel bp 4

theorem gutzwiller_entropy_offset_nonpos {t sGga : Int} (ht : 0 <= t) (hs : 0 <= sGga) :
    -(t * sGga) <= 0 := by
  have hp : 0 <= t * sGga := Int.mul_nonneg ht hs
  have hn := Int.neg_le_neg hp
  rw [Int.neg_zero] at hn
  exact hn

end BirchMurnaghanIronEos
