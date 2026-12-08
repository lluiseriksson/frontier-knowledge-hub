namespace ConformalSolitonResolutionEquivalences

def lorentzRestMassSq (e px py pz : Int) : Int :=
  e * e - (px * px + py * py + pz * pz)

def totalEnergy (e1 e2 : Int) : Int := e1 + e2

def dot3Mom (px1 py1 pz1 px2 py2 pz2 : Int) : Int :=
  px1 * px2 + py1 * py2 + pz1 * pz2

def wethGapBound (mg delta : Int) : Int := 2 * mg + delta

theorem triple_5_3_4_rest_mass : lorentzRestMassSq 5 3 0 0 = 16 := by rfl

theorem triple_13_5_12_rest_mass : lorentzRestMassSq 13 5 12 0 = 0 := by rfl

theorem subluminal_13_5_4_2_pos : 0 < lorentzRestMassSq 13 5 4 2 := by decide

theorem subluminal_17_8_6_1_pos : 0 < lorentzRestMassSq 17 8 6 1 := by decide

theorem rest_mass_symmetric_px (e px py pz : Int) :
    lorentzRestMassSq e (-px) py pz = lorentzRestMassSq e px py pz := by
  unfold lorentzRestMassSq
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem rest_mass_symmetric_py (e px py pz : Int) :
    lorentzRestMassSq e px (-py) pz = lorentzRestMassSq e px py pz := by
  unfold lorentzRestMassSq
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem rest_mass_symmetric_pz (e px py pz : Int) :
    lorentzRestMassSq e px py (-pz) = lorentzRestMassSq e px py pz := by
  unfold lorentzRestMassSq
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem zero_momentum_rest_mass (e : Int) :
    lorentzRestMassSq e 0 0 0 = e * e := by
  unfold lorentzRestMassSq
  rw [Int.mul_zero, Int.add_zero, Int.add_zero, Int.sub_zero]

theorem energy_strict_gt_zero_mom (e px py pz : Int) (h : 0 < lorentzRestMassSq e px py pz) :
    px * px + py * py + pz * pz < e * e := by
  exact Int.sub_pos.mp h

theorem boost_one_d_identity (e p b c : Int) :
    (c * e - b * p) * (c * e - b * p) - (c * p - b * e) * (c * p - b * e) =
      (c * c - b * b) * (e * e - p * p) := by
  rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
  rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
  rw [Int.mul_sub, Int.sub_mul, Int.sub_mul]
  rw [Int.mul_comm (c * e) (b * p), Int.mul_comm (c * p) (b * e)]
  have hcross : b * p * (c * e) = b * e * (c * p) := by
    rw [Int.mul_assoc b p (c * e), Int.mul_left_comm p c e, Int.mul_comm p e]
    rw [← Int.mul_left_comm e c p, ← Int.mul_assoc b e (c * p)]
  rw [hcross]
  have hp1 : b * p * (b * p) = b * b * (p * p) := by
    rw [Int.mul_assoc b p (b * p), Int.mul_left_comm p b p, ← Int.mul_assoc b b (p * p)]
  have hp2 : b * e * (b * e) = b * b * (e * e) := by
    rw [Int.mul_assoc b e (b * e), Int.mul_left_comm e b e, ← Int.mul_assoc b b (e * e)]
  have hc1 : c * e * (c * e) = c * c * (e * e) := by
    rw [Int.mul_assoc c e (c * e), Int.mul_left_comm e c e, ← Int.mul_assoc c c (e * e)]
  have hc2 : c * p * (c * p) = c * c * (p * p) := by
    rw [Int.mul_assoc c p (c * p), Int.mul_left_comm p c p, ← Int.mul_assoc c c (p * p)]
  rw [hc1, hp1, hc2, hp2]
  have hs1 (u v w : Int) : (u - w) - (v - w) = u - v := by
    rw [@Int.sub_eq_add_neg (u - w) (v - w), @Int.sub_eq_add_neg u w, @Int.sub_eq_add_neg v w]
    rw [Int.neg_add, Int.neg_neg, Int.add_assoc u (-w) (-v + w)]
    rw [Int.add_comm (-v) w, ← Int.add_assoc (-w) w (-v), Int.add_left_neg, Int.zero_add]
    exact (@Int.sub_eq_add_neg u v).symm
  have hs2 (x y z w : Int) : (x - y) - (z - w) = (x + w) - (z + y) := by
    rw [@Int.sub_eq_add_neg (x - y) (z - w), @Int.sub_eq_add_neg x y, @Int.sub_eq_add_neg z w]
    rw [Int.neg_add, Int.neg_neg, Int.add_assoc x (-y) (-z + w)]
    rw [Int.add_left_comm (-y) (-z) w, Int.add_comm (-y) w]
    rw [← Int.add_assoc (-z) w (-y), Int.add_comm (-z) w, Int.add_assoc w (-z) (-y)]
    rw [← Int.add_assoc x w (-z + -y), ← @Int.neg_add z y]
    exact (@Int.sub_eq_add_neg (x + w) (z + y)).symm
  have hL : c * c * (e * e) - b * e * (c * p) - (b * e * (c * p) - b * b * (p * p)) -
      (c * c * (p * p) - b * e * (c * p) - (b * e * (c * p) - b * b * (e * e))) =
      c * c * (e * e) + b * b * (p * p) - (c * c * (p * p) + b * b * (e * e)) := by
    rw [hs2 (c * c * (e * e)) (b * e * (c * p)) (b * e * (c * p)) (b * b * (p * p))]
    rw [hs2 (c * c * (p * p)) (b * e * (c * p)) (b * e * (c * p)) (b * b * (e * e))]
    exact hs1 (c * c * (e * e) + b * b * (p * p)) (c * c * (p * p) + b * b * (e * e))
      (b * e * (c * p) + b * e * (c * p))
  rw [hL, hs2 (c * c * (e * e)) (b * b * (e * e)) (c * c * (p * p)) (b * b * (p * p))]

theorem weth_gap_exceeds_two_mg (mg delta : Int) (hd : 0 < delta) :
    2 * mg < wethGapBound mg delta := by
  unfold wethGapBound
  exact Int.lt_add_of_pos_right (2 * mg) hd

theorem threshold_exceeds_ground_mass (mg b0 : Int) (hm : 0 < mg) (hb : 2 * mg < b0) :
    mg < b0 := by
  have h2 : mg < 2 * mg := by
    rw [Int.two_mul]
    exact Int.lt_add_of_pos_left mg hm
  exact Int.lt_trans h2 hb

theorem rest_mass_factor_difference (e p : Int) :
    e * e - p * p = (e - p) * (e + p) := by
  rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.mul_comm p e]
  rw [@Int.sub_eq_add_neg (e * e + e * p) (e * p + p * p), Int.neg_add]
  rw [Int.add_assoc (e * e) (e * p) (-(e * p) + -(p * p))]
  rw [← Int.add_assoc (e * p) (-(e * p)) (-(p * p)), Int.add_right_neg, Int.zero_add]
  exact (@Int.sub_eq_add_neg (e * e) (p * p)).symm

theorem subluminal_gamma_den_pos (b c : Int) (h : b * b < c * c) :
    0 < c * c - b * b := by
  exact Int.sub_pos.mpr h

theorem total_energy_add_comm (e1 e2 : Int) :
    totalEnergy e1 e2 = totalEnergy e2 e1 := by
  exact Int.add_comm e1 e2

theorem total_energy_nonneg (e1 e2 : Int) (h1 : 0 ≤ e1) (h2 : 0 ≤ e2) :
    0 ≤ totalEnergy e1 e2 := by
  exact Int.add_nonneg h1 h2

theorem rest_mass_scale_sq (k e px py pz : Int) :
    lorentzRestMassSq (k * e) (k * px) (k * py) (k * pz) =
      k * k * lorentzRestMassSq e px py pz := by
  unfold lorentzRestMassSq
  have hk (u : Int) : k * u * (k * u) = k * k * (u * u) := by
    rw [Int.mul_assoc k u (k * u), Int.mul_left_comm u k u, ← Int.mul_assoc k k (u * u)]
  rw [hk e, hk px, hk py, hk pz]
  rw [← Int.mul_add, ← Int.mul_add, ← Int.mul_sub]

theorem bubble_pair_10_6_vs_17_8_9 :
    0 < lorentzRestMassSq 10 6 0 0 ∧ 0 < lorentzRestMassSq 17 8 9 0 := by
  exact ⟨by decide, by decide⟩

theorem bubble_pair_25_vs_29 :
    0 < lorentzRestMassSq 25 15 12 0 ∧ 0 < lorentzRestMassSq 29 (-20) 0 0 := by
  exact ⟨by decide, by decide⟩

theorem sub_threshold_monotone (m b1 b2 : Int) (h1 : m < b1) (h2 : b1 ≤ b2) :
    m < b2 := by
  exact Int.lt_of_lt_of_le h1 h2

end ConformalSolitonResolutionEquivalences
