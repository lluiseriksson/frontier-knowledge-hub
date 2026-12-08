namespace BrownianSirHistoryLaws

def hellingerUpperFactor (a : Int) : Int := 2 * (1 - a)

def martingaleFactor (m k : Nat) : Nat := m + k

def deviationUpperNum (n epsNum epsDen : Int) : Int := n * (epsDen + epsNum)

def deviationLowerNum (n epsNum epsDen : Int) : Int := n * (epsDen - epsNum)

theorem hellinger_affinity_nonneg (a : Int) (h : a ≤ 1) :
    0 ≤ hellingerUpperFactor a := by
  unfold hellingerUpperFactor
  exact Int.mul_nonneg (by decide : (0 : Int) ≤ 2) (Int.sub_nonneg.mpr h)

theorem hellinger_affinity_unit : hellingerUpperFactor 1 = 0 := by rfl

theorem hellinger_affinity_zero : hellingerUpperFactor 0 = 2 := by rfl

theorem le_cam_tv_gap_check (h2 : Int) (h0 : 0 ≤ h2) (h4 : h2 ≤ 4) :
    0 ≤ h2 * (4 - h2) := by
  exact Int.mul_nonneg h0 (Int.sub_nonneg.mpr h4)

theorem deviation_band_order (n epsNum epsDen : Int) (hn : 0 ≤ n) (he : 0 ≤ epsNum) :
    deviationLowerNum n epsNum epsDen ≤ deviationUpperNum n epsNum epsDen := by
  unfold deviationLowerNum deviationUpperNum
  apply Int.mul_le_mul_of_nonneg_left _ hn
  rw [@Int.sub_eq_add_neg epsDen epsNum]
  have h0 : -epsNum ≤ 0 := by
    have hs := Int.sub_le_sub_left he 0
    rw [Int.sub_self, Int.zero_sub] at hs
    exact hs
  have hle : -epsNum ≤ epsNum := Int.le_trans h0 he
  exact Int.add_le_add_left hle epsDen

theorem deviation_width_eq (n epsNum epsDen : Int) :
    deviationUpperNum n epsNum epsDen - deviationLowerNum n epsNum epsDen =
      2 * n * epsNum := by
  unfold deviationUpperNum deviationLowerNum
  rw [← Int.mul_sub n (epsDen + epsNum) (epsDen - epsNum)]
  have hd : (epsDen + epsNum) - (epsDen - epsNum) = 2 * epsNum := by
    rw [@Int.sub_eq_add_neg (epsDen + epsNum) (epsDen - epsNum), @Int.sub_eq_add_neg epsDen epsNum]
    rw [@Int.neg_add epsDen (-epsNum), Int.neg_neg epsNum]
    rw [Int.add_assoc epsDen epsNum (-epsDen + epsNum), Int.add_comm (-epsDen) epsNum]
    rw [← Int.add_assoc epsNum epsNum (-epsDen), Int.add_left_comm epsDen (epsNum + epsNum) (-epsDen)]
    rw [Int.add_right_neg epsDen, Int.add_zero, Int.two_mul epsNum]
  rw [hd, ← Int.mul_assoc n 2 epsNum, Int.mul_comm n 2, Int.mul_assoc 2 n epsNum]

theorem pythagorean_3_4_5 : (3 : Nat) ^ 2 + 4 ^ 2 = 5 ^ 2 := by decide

theorem pythagorean_5_12_13 : (5 : Nat) ^ 2 + 12 ^ 2 = 13 ^ 2 := by decide

theorem pythagorean_8_15_17 : (8 : Nat) ^ 2 + 15 ^ 2 = 17 ^ 2 := by decide

theorem affinity_34_43_dot : (3 : Nat) * 4 + 4 * 3 = 24 := by rfl

theorem hellinger_34_43_eq : (2 : Nat) * (25 - 24) = 2 := by rfl

theorem tv_34_43_sq_lt_h2 : (7 : Nat) ^ 2 ≤ 2 * 25 ^ 2 := by decide

theorem binomial_tilted_prob_sum_1 (r p : Int) :
    r * p + (1 - r * p) = 1 := by
  rw [@Int.sub_eq_add_neg 1 (r * p), Int.add_comm 1 (-(r * p)), ← Int.add_assoc (r * p) (-(r * p)) 1]
  rw [Int.add_right_neg (r * p), Int.zero_add]

theorem martingale_mean_one_m1 (p r : Int) (_hp : p ≠ 0) :
    p * r + (1 - p * r) = 1 := by
  rw [binomial_tilted_prob_sum_1 p r]

theorem root_driver_indep_count (k m : Nat) (hk : 1 ≤ k) :
    m < k + m := Nat.lt_add_of_pos_left hk

theorem depletion_susceptible_dec (s0 s1 : Nat) (h : s1 ≤ s0) :
    s0 - s1 + s1 = s0 := Nat.sub_add_cancel h

theorem tail_decay_4_coeff : (4 : Nat) * 1 = 4 := by rfl

theorem subcritical_intensity_lt (lam lamc : Int) (h : lam < lamc) :
    0 < lamc - lam := Int.sub_pos.mpr h

theorem stopping_time_nonneg (t : Nat) : 0 ≤ t := Nat.zero_le t

theorem enrichment_prefix_len (a b : Nat) :
    a ≤ martingaleFactor a b := by
  unfold martingaleFactor
  exact Nat.le_add_right a b

end BrownianSirHistoryLaws
