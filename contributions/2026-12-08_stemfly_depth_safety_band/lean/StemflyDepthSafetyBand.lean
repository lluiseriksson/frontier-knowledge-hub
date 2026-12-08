/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11683
  Zhu et al. — STEMFly Obstacle Depth Clearance & IMU Altitude Deadband
  (20 theorems, Init-only).
-/

namespace StemflyDepthSafetyBand

def closeMask (d tau : Int) : Nat := if d <= tau then 1 else 0

def imuGuidance (h hmin hmax : Int) : Int :=
  if h < hmin then 1 else if hmax < h then -1 else 0

theorem closeMask_le_one (d tau : Int) : closeMask d tau <= 1 := by
  unfold closeMask
  split <;> decide

theorem closeMask_hit {d tau : Int} (h : d <= tau) : closeMask d tau = 1 := by
  unfold closeMask
  split
  · rfl
  · next hn => exact absurd h hn

theorem closeMask_miss {d tau : Int} (h : tau < d) : closeMask d tau = 0 := by
  unfold closeMask
  split
  · next hle => exact absurd h (Int.not_lt_of_ge hle)
  · rfl

theorem closeMask_mono_tau {d t1 t2 : Int} (h : t1 <= t2) :
    closeMask d t1 <= closeMask d t2 := by
  unfold closeMask
  split
  · next h1 =>
    split
    · exact Nat.le_refl 1
    · next hn2 => exact absurd (Int.le_trans h1 h) hn2
  · exact Nat.zero_le _

theorem closeMask_anti_d {d1 d2 tau : Int} (h : d1 <= d2) :
    closeMask d2 tau <= closeMask d1 tau := by
  unfold closeMask
  split
  · next h2 =>
    split
    · exact Nat.le_refl 1
    · next hn1 => exact absurd (Int.le_trans h h2) hn1
  · exact Nat.zero_le _

theorem imuGuidance_ascend {h hmin hmax : Int} (hlt : h < hmin) :
    imuGuidance h hmin hmax = 1 := by
  unfold imuGuidance
  split
  · rfl
  · next hn => exact absurd hlt hn

theorem imuGuidance_safe {h hmin hmax : Int} (h1 : hmin <= h) (h2 : h <= hmax) :
    imuGuidance h hmin hmax = 0 := by
  unfold imuGuidance
  split
  · next hlt => exact absurd hlt (Int.not_lt_of_ge h1)
  · split
    · next hgt => exact absurd hgt (Int.not_lt_of_ge h2)
    · rfl

theorem imuGuidance_descend {h hmin hmax : Int} (hord : hmin <= hmax) (hgt : hmax < h) :
    imuGuidance h hmin hmax = -1 := by
  unfold imuGuidance
  split
  · next hlt => exact absurd (Int.lt_trans hgt hlt) (Int.not_lt_of_ge hord)
  · rfl

theorem imuGuidance_ge_neg1 (h hmin hmax : Int) : -1 <= imuGuidance h hmin hmax := by
  unfold imuGuidance
  split
  · decide
  · split <;> decide

theorem imuGuidance_le_one (h hmin hmax : Int) : imuGuidance h hmin hmax <= 1 := by
  unfold imuGuidance
  split
  · decide
  · split <;> decide

theorem imuGuidance_at_min {hmin hmax : Int} (hord : hmin <= hmax) :
    imuGuidance hmin hmin hmax = 0 :=
  imuGuidance_safe (Int.le_refl hmin) hord

theorem imuGuidance_at_max {hmin hmax : Int} (hord : hmin <= hmax) :
    imuGuidance hmax hmin hmax = 0 :=
  imuGuidance_safe hord (Int.le_refl hmax)

theorem ratioSum_le_area {hits area : Nat} (h : hits <= area) :
    hits <= area := h

theorem ratioSum_two_le (d1 d2 tau : Int) :
    closeMask d1 tau + closeMask d2 tau <= 2 :=
  Nat.add_le_add (closeMask_le_one d1 tau) (closeMask_le_one d2 tau)

theorem imu_band_nonneg {hmin hmax : Int} (h : hmin <= hmax) :
    0 <= hmax - hmin :=
  Int.sub_nonneg_of_le h

theorem imu_band_zero (h : Int) : h - h = 0 := Int.sub_self h

theorem closeMask_sample_hit : closeMask 2 3 = 1 := rfl

theorem closeMask_sample_miss : closeMask 5 3 = 0 := rfl

theorem imuGuidance_sample_safe : imuGuidance 4 2 6 = 0 := rfl

theorem imuGuidance_sample_asc : imuGuidance 1 2 6 = 1 := rfl

end StemflyDepthSafetyBand
