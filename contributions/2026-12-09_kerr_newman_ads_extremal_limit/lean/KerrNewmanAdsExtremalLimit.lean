namespace KerrNewmanAdsExtremalLimit

def twoRpMass (rP a q : Int) : Int := (rP * rP + a * a) * (1 + rP * rP) + q * q
def deltaR (r m a q : Int) : Int := (r * r + a * a) * (1 + r * r) - 2 * m * r + q * q
def xiAdS (a : Int) : Int := 1 - a * a
def massExcessNum (rP a q : Int) : Int := a * a * (1 + rP * rP) + q * q
def admEnergyScaled (m g xi : Int) : Int := m * g * (xi * xi)

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  cases Int.le_total 0 x with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 ≤ -x := Int.neg_nonneg.mpr h
    have hm := Int.mul_nonneg hn hn
    rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at hm
    exact hm

private theorem swap4 (a b c d : Int) : (a + b) + (c + d) = (a + c) + (b + d) := by
  rw [Int.add_assoc, ← Int.add_assoc b c d, Int.add_comm b c, Int.add_assoc c b d, ← Int.add_assoc]

theorem thm01_mass_num_pos (rP a q : Int) (hr : rP ≠ 0) :
    0 < twoRpMass rP a q := by
  dsimp [twoRpMass]
  have hr2 : 0 < rP * rP := by
    cases Int.lt_trichotomy rP 0 with
    | inl hn =>
      have hp : 0 < -rP := Int.neg_pos.mpr hn
      have hm := Int.mul_pos hp hp
      rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at hm
      exact hm
    | inr hrest =>
      cases hrest with
      | inl hz => exact False.elim (hr hz)
      | inr hp => exact Int.mul_pos hp hp
  have h1 : 0 < 1 + rP * rP := by
    have ha := Int.add_le_add_left (sq_nonneg rP) 1
    rw [Int.add_zero] at ha
    exact Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) ha
  have hsum : 0 < rP * rP + a * a := by
    have ha := Int.add_le_add_left (sq_nonneg a) (rP * rP)
    rw [Int.add_zero] at ha
    exact Int.lt_of_lt_of_le hr2 ha
  have hp := Int.mul_pos hsum h1
  have ha := Int.add_le_add_left (sq_nonneg q) ((rP * rP + a * a) * (1 + rP * rP))
  rw [Int.add_zero] at ha
  exact Int.lt_of_lt_of_le hp ha

theorem thm02_schwarzschild_ads_static (rP : Int) :
    twoRpMass rP 0 0 = rP * rP * (1 + rP * rP) := by
  dsimp [twoRpMass]
  rw [Int.add_zero, Int.add_zero]

theorem thm03_mass_decomposition (rP a q : Int) :
    twoRpMass rP a q = twoRpMass rP 0 0 + massExcessNum rP a q := by
  rw [thm02_schwarzschild_ads_static rP]
  dsimp [twoRpMass, massExcessNum]
  rw [Int.add_mul (rP * rP) (a * a) (1 + rP * rP), Int.add_assoc]

theorem thm04_mass_excess_nonneg (rP a q : Int) :
    0 ≤ massExcessNum rP a q := by
  dsimp [massExcessNum]
  have h1 : 0 ≤ 1 + rP * rP := Int.add_nonneg (by decide : (0 : Int) ≤ 1) (sq_nonneg rP)
  exact Int.add_nonneg (Int.mul_nonneg (sq_nonneg a) h1) (sq_nonneg q)

theorem thm05_static_lower_bound (rP a q : Int) :
    twoRpMass rP 0 0 ≤ twoRpMass rP a q := by
  rw [thm03_mass_decomposition rP a q]
  have ha := Int.add_le_add_left (thm04_mass_excess_nonneg rP a q) (twoRpMass rP 0 0)
  rw [Int.add_zero] at ha
  exact ha

theorem thm06_horizon_delta_zero_iff (rP m a q : Int) (hm : 2 * m * rP = twoRpMass rP a q) :
    deltaR rP m a q = 0 := by
  dsimp [deltaR]
  dsimp [twoRpMass] at hm
  have s1 : (rP * rP + a * a) * (1 + rP * rP) - 2 * m * rP + q * q =
      ((rP * rP + a * a) * (1 + rP * rP) + q * q) - 2 * m * rP := by
    have e1 : (rP * rP + a * a) * (1 + rP * rP) - 2 * m * rP =
        (rP * rP + a * a) * (1 + rP * rP) + -(2 * m * rP) := Int.sub_eq_add_neg
    have e2 : (rP * rP + a * a) * (1 + rP * rP) + q * q - 2 * m * rP =
        ((rP * rP + a * a) * (1 + rP * rP) + q * q) + -(2 * m * rP) := Int.sub_eq_add_neg
    rw [e1, e2, Int.add_assoc, Int.add_comm (-(2 * m * rP)) (q * q), ← Int.add_assoc]
  rw [s1, ← hm, Int.sub_self]

theorem thm07_mass_even_in_spin_charge (rP a q : Int) :
    twoRpMass rP (-a) (-q) = twoRpMass rP a q := by
  dsimp [twoRpMass]
  have ha : (-a) * (-a) = a * a := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
  have hq : (-q) * (-q) = q * q := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
  rw [ha, hq]

theorem thm08_mass_even_in_horizon (rP a q : Int) :
    twoRpMass (-rP) a q = twoRpMass rP a q := by
  dsimp [twoRpMass]
  have hr : (-rP) * (-rP) = rP * rP := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
  rw [hr]

theorem thm09_xi_pos_subextremal_spin (a : Int) (ha : a * a < 1) :
    0 < xiAdS a := by
  dsimp [xiAdS]
  exact Int.sub_pos.mpr ha

theorem thm10_xi_le_one (a : Int) : xiAdS a ≤ 1 := by
  dsimp [xiAdS]
  have ha := Int.sub_le_sub_left (sq_nonneg a) 1
  rw [Int.sub_zero] at ha
  exact ha

theorem thm11_angular_momentum_bound (a m : Int) (ha0 : 0 ≤ a) (ha1 : a ≤ 1) (hm : 0 ≤ m) :
    a * m ≤ m := by
  have h1 := Int.mul_le_mul_of_nonneg_right ha1 hm
  rw [Int.one_mul] at h1
  have _ := ha0
  exact h1

theorem thm12_mass_monotone_in_charge (rP a q1 q2 : Int) (hq : q1 * q1 ≤ q2 * q2) :
    twoRpMass rP a q1 ≤ twoRpMass rP a q2 := by
  dsimp [twoRpMass]
  exact Int.add_le_add_left hq ((rP * rP + a * a) * (1 + rP * rP))

theorem thm13_mass_monotone_in_spin (rP a1 a2 q : Int) (ha : a1 * a1 ≤ a2 * a2) :
    twoRpMass rP a1 q ≤ twoRpMass rP a2 q := by
  dsimp [twoRpMass]
  have h1 : 0 ≤ 1 + rP * rP := Int.add_nonneg (by decide : (0 : Int) ≤ 1) (sq_nonneg rP)
  exact Int.add_le_add_right
    (Int.mul_le_mul_of_nonneg_right (Int.add_le_add_left ha (rP * rP)) h1) (q * q)

theorem thm14_ads_curvature_boost (rP : Int) (hr : rP ≠ 0) :
    rP * rP < rP * rP * (1 + rP * rP) + 1 := by
  have h1 : 0 < rP * rP := by
    cases Int.lt_trichotomy rP 0 with
    | inl hn =>
      have hp : 0 < -rP := Int.neg_pos.mpr hn
      have hm := Int.mul_pos hp hp
      rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at hm
      exact hm
    | inr hrest =>
      cases hrest with
      | inl hz => exact False.elim (hr hz)
      | inr hp => exact Int.mul_pos hp hp
  have hs : rP * rP ≤ rP * rP * (1 + rP * rP) := by
    have hge1 : 1 ≤ 1 + rP * rP := by
      have ha := Int.add_le_add_left (sq_nonneg rP) 1
      rw [Int.add_zero] at ha
      exact ha
    have hm := Int.mul_le_mul_of_nonneg_left hge1 (Int.le_of_lt h1)
    rw [Int.mul_one] at hm
    exact hm
  have ha := Int.add_lt_add_left (by decide : (0 : Int) < 1) (rP * rP * (1 + rP * rP))
  rw [Int.add_zero] at ha
  exact Int.lt_of_le_of_lt hs ha

theorem thm15_delta_r_shift_q (r m a q1 q2 : Int) :
    deltaR r m a q2 - deltaR r m a q1 = q2 * q2 - q1 * q1 := by
  dsimp [deltaR]
  have s1 : (r * r + a * a) * (1 + r * r) - 2 * m * r + q2 * q2 -
      ((r * r + a * a) * (1 + r * r) - 2 * m * r + q1 * q1) =
      ((r * r + a * a) * (1 + r * r) - 2 * m * r + q2 * q2) +
      -((r * r + a * a) * (1 + r * r) - 2 * m * r + q1 * q1) := Int.sub_eq_add_neg
  have s2 : q2 * q2 - q1 * q1 = q2 * q2 + -(q1 * q1) := Int.sub_eq_add_neg
  rw [s1, s2, Int.neg_add,
      swap4 ((r * r + a * a) * (1 + r * r) - 2 * m * r) (q2 * q2)
            (-((r * r + a * a) * (1 + r * r) - 2 * m * r)) (-(q1 * q1)),
      Int.add_right_neg, Int.zero_add]

theorem thm16_adm_energy_even_xi (m g xi : Int) :
    admEnergyScaled m g (-xi) = admEnergyScaled m g xi := by
  dsimp [admEnergyScaled]
  have hx : (-xi) * (-xi) = xi * xi := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
  rw [hx]

theorem thm17_mass_excess_even (rP a q : Int) :
    massExcessNum (-rP) (-a) (-q) = massExcessNum rP a q := by
  dsimp [massExcessNum]
  have hr : (-rP) * (-rP) = rP * rP := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
  have ha : (-a) * (-a) = a * a := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
  have hq : (-q) * (-q) = q * q := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
  rw [hr, ha, hq]

theorem thm18_flat_limit_xi_one : xiAdS 0 = 1 := by decide

theorem thm19_extremal_rn_r1_mass : twoRpMass 1 0 1 = 3 := by decide

theorem thm20_subextremal_spin_strict_drop (a : Int) (ha : a ≠ 0) :
    xiAdS a < 1 := by
  dsimp [xiAdS]
  have hsq : 0 < a * a := by
    cases Int.lt_trichotomy a 0 with
    | inl hn =>
      have hp : 0 < -a := Int.neg_pos.mpr hn
      have hm := Int.mul_pos hp hp
      rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at hm
      exact hm
    | inr hrest =>
      cases hrest with
      | inl hz => exact False.elim (ha hz)
      | inr hp => exact Int.mul_pos hp hp
  have hn := Int.neg_lt_neg hsq
  rw [Int.neg_zero] at hn
  have ha0 := Int.add_lt_add_left hn 1
  rw [Int.add_zero, ← Int.sub_eq_add_neg] at ha0
  exact ha0

end KerrNewmanAdsExtremalLimit
