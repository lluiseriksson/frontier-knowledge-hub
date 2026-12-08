namespace NonreciprocalFrictionTempPartition

/-- Weighted thermal conservation functional `(s - d) * tA + (s + d) * tB`. -/
def weightedTempSum (s d tA tB : Int) : Int := (s - d) * tA + (s + d) * tB

/-- Two-bath effective ratio numerator difference `(s + d) * (s - dx) - (s - d) * (s + dx)`. -/
def thermalExcessDiff (s d dx : Int) : Int := (s + d) * (s - dx) - (s - d) * (s + dx)

/-- Symmetric equilibrium sum `2 * s * tB`. -/
def doubledBath (s tB : Int) : Int := 2 * (s * tB)

theorem weightedTempSum_equipartition (s d t : Int) :
    weightedTempSum s d t t = doubledBath s t := by
  dsimp [weightedTempSum, doubledBath]
  rw [← Int.add_mul (s - d) (s + d) t]
  rw [Int.sub_eq_add_neg, Int.add_assoc s (-d) (s + d), Int.add_comm (-d) (s + d)]
  rw [Int.add_assoc s d (-d), Int.add_right_neg, Int.add_zero]
  rw [← Int.two_mul s, Int.mul_assoc]

theorem weightedTempSum_zero_delta (s tA tB : Int) :
    weightedTempSum s 0 tA tB = s * (tA + tB) := by
  dsimp [weightedTempSum]
  rw [Int.sub_zero, Int.add_zero, ← Int.mul_add]

theorem thermalExcessDiff_equipartition (s d : Int) :
    thermalExcessDiff s d d = 0 := by
  dsimp [thermalExcessDiff]
  rw [Int.mul_comm (s + d) (s - d), Int.sub_self]

theorem thermalExcessDiff_ivlev (s d : Int) :
    thermalExcessDiff s d 0 = 2 * (s * d) := by
  dsimp [thermalExcessDiff]
  rw [Int.sub_zero, Int.add_zero, Int.add_mul, Int.sub_mul]
  rw [Int.sub_eq_add_neg (a := s * s + d * s) (b := s * s - d * s)]
  rw [Int.sub_eq_add_neg (a := s * s) (b := d * s), Int.neg_add (a := s * s) (b := -(d * s)), Int.neg_neg]
  rw [Int.add_assoc (s * s) (d * s) (-(s * s) + d * s), Int.add_comm (d * s) (-(s * s) + d * s)]
  rw [← Int.add_assoc (s * s) (-(s * s) + d * s) (d * s)]
  rw [← Int.add_assoc (s * s) (-(s * s)) (d * s), Int.add_right_neg, Int.zero_add]
  rw [← Int.two_mul (d * s), Int.mul_comm d s]

private theorem diff_twice (s dx : Int) : (s - dx) - (s + dx) = -(2 * dx) := by
  rw [Int.sub_eq_add_neg (a := s - dx) (b := s + dx), Int.sub_eq_add_neg (a := s) (b := dx)]
  rw [Int.neg_add (a := s) (b := dx), Int.add_assoc s (-dx) (-s + -dx)]
  rw [Int.add_comm (-dx) (-s + -dx), Int.add_assoc (-s) (-dx) (-dx)]
  rw [← Int.add_assoc s (-s) (-dx + -dx), Int.add_right_neg, Int.zero_add]
  rw [← Int.neg_add (a := dx) (b := dx), ← Int.two_mul dx]

private theorem sum_twice (s dx : Int) : (s - dx) + (s + dx) = 2 * s := by
  rw [Int.sub_eq_add_neg, Int.add_assoc s (-dx) (s + dx), Int.add_comm (-dx) (s + dx)]
  rw [Int.add_assoc s dx (-dx), Int.add_right_neg, Int.add_zero]
  exact (Int.two_mul s).symm

theorem thermalExcessDiff_exact (s d dx : Int) :
    thermalExcessDiff s d dx = 2 * s * (d - dx) := by
  dsimp [thermalExcessDiff]
  rw [Int.add_mul s d (s - dx), Int.sub_mul s d (s + dx)]
  rw [Int.sub_eq_add_neg (a := s * (s - dx) + d * (s - dx)) (b := s * (s + dx) - d * (s + dx))]
  rw [Int.sub_eq_add_neg (a := s * (s + dx)) (b := d * (s + dx))]
  rw [Int.neg_add (a := s * (s + dx)) (b := -(d * (s + dx))), Int.neg_neg]
  rw [Int.add_assoc (s * (s - dx)) (d * (s - dx)) (-(s * (s + dx)) + d * (s + dx))]
  rw [Int.add_comm (d * (s - dx)) (-(s * (s + dx)) + d * (s + dx))]
  rw [Int.add_assoc (-(s * (s + dx))) (d * (s + dx)) (d * (s - dx))]
  rw [← Int.add_assoc (s * (s - dx)) (-(s * (s + dx))) (d * (s + dx) + d * (s - dx))]
  rw [← Int.sub_eq_add_neg (a := s * (s - dx)) (b := s * (s + dx)), ← Int.mul_sub s (s - dx) (s + dx)]
  rw [diff_twice s dx, Int.mul_neg]
  rw [Int.add_comm (d * (s + dx)) (d * (s - dx)), ← Int.mul_add d (s - dx) (s + dx)]
  rw [sum_twice s dx, Int.mul_comm d (2 * s), Int.mul_comm s (2 * dx)]
  rw [Int.mul_assoc 2 dx s, Int.mul_comm dx s, ← Int.mul_assoc 2 s dx]
  rw [Int.add_comm (-(2 * s * dx)) (2 * s * d), ← Int.sub_eq_add_neg, ← Int.mul_sub]

theorem nonreciprocal_stability_margin_pos {s d : Int} (h : d < s) :
    0 < s - d := Int.sub_pos.mpr h

theorem nonreciprocal_plus_pos {s d : Int} (hs : 0 < s) (hd : 0 <= d) :
    0 < s + d := Int.lt_of_lt_of_le hs (by
  have ha := Int.add_le_add_left hd s
  rw [Int.add_zero] at ha
  exact ha)

theorem exchange_fraction_den_pos {gamma nuEx : Int} (hg : 0 < gamma) (hn : 0 <= nuEx) :
    0 < gamma + nuEx := Int.lt_of_lt_of_le hg (by
  have ha := Int.add_le_add_left hn gamma
  rw [Int.add_zero] at ha
  exact ha)

theorem exchange_fraction_le_den {gamma nuEx : Int} (hg : 0 <= gamma) :
    nuEx <= gamma + nuEx := by
  have ha := Int.add_le_add_right hg nuEx
  rw [Int.zero_add] at ha
  exact ha

theorem two_baths_harmonic_gap {s d : Int} (hs : 0 <= s) (hd : 0 <= d) :
    s - d <= s + d := by
  have _ := hs
  have hn : -d <= 0 := by
    have t := Int.neg_le_neg hd
    rw [Int.neg_zero] at t
    exact t
  rw [Int.sub_eq_add_neg]
  exact Int.add_le_add_left (Int.le_trans hn hd) s

theorem pseudomass_energy_nonneg {kA s d : Int} (hk : 0 <= kA) (hd : 0 <= s + d) :
    0 <= kA * (s + d) := Int.mul_nonneg hk hd

theorem friction_damping_rate_pos {gamma : Int} (h : 0 < gamma) : 0 < 2 * gamma :=
  Int.mul_pos (by decide : (0 : Int) < 2) h

theorem two_scale_memory_nonneg {nuInf nu0 : Int} (h : nu0 <= nuInf) :
    0 <= nuInf - nu0 := Int.sub_nonneg.mpr h

theorem nonreciprocity_symmetry_flip (s d : Int) :
    (s + (-d)) = s - d := (Int.sub_eq_add_neg (a := s) (b := d)).symm

theorem species_count_binary : (1 : Nat) + 1 = 2 := rfl

theorem spatial_dim_pair : (2 : Nat) <= 3 := by decide

theorem steady_ode_flux_cancel (f : Int) : f + (-f) = 0 := Int.add_right_neg f

theorem exchange_decay_monotone {t1 t2 : Int} (h : t1 <= t2) :
    t1 - t2 <= 0 := by
  have t := Int.sub_le_sub_right h t2
  rw [Int.sub_self] at t
  exact t

theorem kinetic_temp_nonneg {tb : Int} (hb : 0 <= tb) : 0 <= tb := hb

theorem temperature_partition_comm (tA tB : Int) : tA + tB = tB + tA := Int.add_comm tA tB

end NonreciprocalFrictionTempPartition
