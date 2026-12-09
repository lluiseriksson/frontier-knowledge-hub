namespace DarkMatterHaloKerrQnmShift

def localSpinNum (expPhiSq chiBh : Int) : Int := expPhiSq * chiBh
def haloSpinDropNum (expPhiSqNum expPhiSqDen chiBh : Int) : Int :=
  (expPhiSqDen - expPhiSqNum) * chiBh
def smarrMassNum (kappaArea4Pi twoOmegaJ : Int) : Int := kappaArea4Pi + twoOmegaJ
def smarrSpinBoundGap (kappaArea4Pi : Int) : Int := kappaArea4Pi
def surfaceGravDen (rH sgh : Int) : Int := 8 * rH * sgh

theorem thm01_halo_spin_suppressed (expNum expDen chiBh : Int)
    (he : expNum ≤ expDen) (hc : 0 ≤ chiBh) :
    localSpinNum expNum chiBh ≤ localSpinNum expDen chiBh :=
  Int.mul_le_mul_of_nonneg_right he hc

theorem thm02_halo_spin_strict_drop (expNum expDen chiBh : Int)
    (he : expNum < expDen) (hc : 0 < chiBh) :
    localSpinNum expNum chiBh < localSpinNum expDen chiBh :=
  Int.mul_lt_mul_of_pos_right he hc

theorem thm03_halo_spin_drop_identity (expNum expDen chiBh : Int) :
    localSpinNum expDen chiBh - localSpinNum expNum chiBh =
      haloSpinDropNum expNum expDen chiBh := by
  dsimp [localSpinNum, haloSpinDropNum]
  rw [Int.sub_mul]

theorem thm04_halo_spin_nonneg (expNum chiBh : Int) (he : 0 ≤ expNum) (hc : 0 ≤ chiBh) :
    0 ≤ localSpinNum expNum chiBh := Int.mul_nonneg he hc

theorem thm05_vacuum_spin_unchanged (chiBh : Int) :
    haloSpinDropNum 1 1 chiBh = 0 := by
  dsimp [haloSpinDropNum]
  exact Int.zero_mul chiBh

theorem thm06_smarr_mass_ge_rotational (kappaArea4Pi twoOmegaJ : Int) (hk : 0 ≤ kappaArea4Pi) :
    twoOmegaJ ≤ smarrMassNum kappaArea4Pi twoOmegaJ := by
  dsimp [smarrMassNum]
  have ha := Int.add_le_add_right hk twoOmegaJ
  rw [Int.zero_add] at ha
  exact ha

theorem thm07_smarr_mass_gt_irred_rotating (kappaArea4Pi twoOmegaJ : Int) (hj : 0 < twoOmegaJ) :
    kappaArea4Pi < smarrMassNum kappaArea4Pi twoOmegaJ := by
  dsimp [smarrMassNum]
  have ha := Int.add_lt_add_left hj kappaArea4Pi
  rw [Int.add_zero] at ha
  exact ha

theorem thm08_smarr_mass_nonneg (kappaArea4Pi twoOmegaJ : Int)
    (hk : 0 ≤ kappaArea4Pi) (hj : 0 ≤ twoOmegaJ) :
    0 ≤ smarrMassNum kappaArea4Pi twoOmegaJ := Int.add_nonneg hk hj

theorem thm09_extremal_zero_kappa (twoOmegaJ : Int) :
    smarrMassNum 0 twoOmegaJ = twoOmegaJ := by
  dsimp [smarrMassNum]
  exact Int.zero_add twoOmegaJ

theorem thm10_schwarzschild_zero_spin (kappaArea4Pi : Int) :
    smarrMassNum kappaArea4Pi 0 = kappaArea4Pi := by
  dsimp [smarrMassNum]
  exact Int.add_zero kappaArea4Pi

theorem thm11_surface_grav_den_pos (rH sgh : Int) (hr : 0 < rH) (hs : 0 < sgh) :
    0 < surfaceGravDen rH sgh := by
  dsimp [surfaceGravDen]
  exact Int.mul_pos (Int.mul_pos (by decide : (0 : Int) < 8) hr) hs

theorem thm12_surface_grav_den_monotone (r1 r2 sgh : Int) (hs : 0 ≤ sgh) (hr : r1 ≤ r2) :
    surfaceGravDen r1 sgh ≤ surfaceGravDen r2 sgh := by
  dsimp [surfaceGravDen]
  exact Int.mul_le_mul_of_nonneg_right
    (Int.mul_le_mul_of_nonneg_left hr (by decide : (0 : Int) ≤ 8)) hs

theorem thm13_redshift_wref_conservation (mu kappa expPhi kappaK : Int)
    (h1 : mu * kappa = expPhi * kappaK) :
    mu * kappa - expPhi * kappaK = 0 := by
  rw [h1, Int.sub_self]

theorem thm14_spin_square_suppression_monotone (e1 e2 chiBh : Int)
    (hc : 0 ≤ chiBh) (h0 : 0 ≤ e1) (hle : e1 ≤ e2) :
    localSpinNum (e1 * e1) chiBh ≤ localSpinNum (e2 * e2) chiBh := by
  dsimp [localSpinNum]
  exact Int.mul_le_mul_of_nonneg_right (Int.mul_le_mul hle hle h0 (Int.le_trans h0 hle)) hc

theorem thm15_kerr_subextremal_spin_bound (chiNum chiDen : Int) (h : chiNum ≤ chiDen) :
    0 ≤ chiDen - chiNum := Int.sub_nonneg.mpr h

theorem thm16_halo_redshift_bound_pos (expNum expDen chiBh : Int)
    (he : expNum < expDen) (hc : 0 < chiBh) :
    0 < haloSpinDropNum expNum expDen chiBh := by
  dsimp [haloSpinDropNum]
  exact Int.mul_pos (Int.sub_pos.mpr he) hc

theorem thm17_smarr_rotational_work_even (k a : Int) :
    (-k) * (-a) = k * a := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem thm18_smarr_gap_self (kappaArea4Pi : Int) :
    smarrSpinBoundGap kappaArea4Pi = kappaArea4Pi := by rfl

theorem thm19_local_spin_scale_homog (k expPhiSq chiBh : Int) :
    localSpinNum expPhiSq (k * chiBh) = k * localSpinNum expPhiSq chiBh := by
  dsimp [localSpinNum]
  exact Int.mul_left_comm expPhiSq k chiBh

theorem thm20_static_halo_surface_den_two : surfaceGravDen 2 1 = 16 := by decide

end DarkMatterHaloKerrQnmShift
