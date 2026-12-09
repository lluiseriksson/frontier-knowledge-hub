-- MovingAverageKMeansKish.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.10064

namespace MovingAverageKMeansKish

def emaNextNum (q a n nBatch : Int) : Int := (q - a) * n + a * nBatch

def emaWeightSqSumNum (q a qOld nBatch : Int) : Int :=
  (q - a) * (q - a) * qOld + a * a * nBatch

def kishWindowNum (a q b : Int) : Int := (2 * q - a) * b

def hartiganLhs (na nb db2 : Int) : Int := nb * (na - 1) * db2

def hartiganRhs (na nb da2 : Int) : Int := na * (nb + 1) * da2

theorem ema_constant_sequence (q a n : Int) (hq : 0 < q) :
    emaNextNum q a n n = q * n := by
  have _ : 0 < q := hq
  dsimp [emaNextNum]
  rw [← Int.add_mul, Int.sub_eq_add_neg]
  have ha : q + -a + a = q + (-a + a) := Int.add_assoc q (-a) a
  rw [ha, Int.add_left_neg, Int.add_zero]

theorem ema_monotone_in_old (q a n1 n2 b : Int) (ha : a <= q) (hn : n1 <= n2) :
    emaNextNum q a n1 b <= emaNextNum q a n2 b := by
  dsimp [emaNextNum]
  have hqa : 0 <= q - a := Int.sub_nonneg.mpr ha
  exact Int.add_le_add_right (Int.mul_le_mul_of_nonneg_left hn hqa) (a * b)

theorem ema_monotone_in_batch (q a n b1 b2 : Int) (ha : 0 <= a) (hb : b1 <= b2) :
    emaNextNum q a n b1 <= emaNextNum q a n b2 := by
  dsimp [emaNextNum]
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left hb ha) ((q - a) * n)

theorem ema_bounded_between (q a n b : Int) (ha0 : 0 <= a) (haq : a <= q) (hnb : n <= b) :
    q * n <= emaNextNum q a n b ∧ emaNextNum q a n b <= q * b := by
  dsimp [emaNextNum]
  have hqa : 0 <= q - a := Int.sub_nonneg.mpr haq
  have hcancel : q - a + a = q := by
    rw [Int.sub_eq_add_neg, Int.add_assoc, Int.add_left_neg, Int.add_zero]
  constructor
  · have hqnb : a * n <= a * b := Int.mul_le_mul_of_nonneg_left hnb ha0
    have hs := Int.add_le_add_left hqnb ((q - a) * n)
    rwa [← Int.add_mul, hcancel] at hs
  · have hqnb : (q - a) * n <= (q - a) * b := Int.mul_le_mul_of_nonneg_left hnb hqa
    have hs := Int.add_le_add_right hqnb (a * b)
    rwa [← Int.add_mul, hcancel] at hs

theorem ema_stationary_q_identity (q a b : Int) :
    (q - a) * (q - a) * (a * b) + a * a * ((2 * q - a) * b) =
      q * q * (a * b) := by
  have hf : (q - a) * (q - a) = q * q - (q * a + q * a) + a * a := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm a q]
    simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
    ac_rfl
  rw [hf]
  have h1 : (q * q - (q * a + q * a) + a * a) * (a * b) + a * a * ((2 * q - a) * b) =
      q * q * (a * b) - (q * a + q * a) * (a * b) + a * a * (a * b) +
        (a * a * (2 * q * b) - a * a * (a * b)) := by
    rw [Int.add_mul, Int.sub_mul, Int.sub_mul (2 * q) a b, Int.mul_sub (a * a)]
  have h2 : (q * a + q * a) * (a * b) = a * a * (2 * q * b) := by
    have h2q : (2 : Int) * q = q + q := by
      have h21 : (2 : Int) = 1 + 1 := rfl
      rw [h21, Int.add_mul, Int.one_mul]
    rw [h2q, Int.add_mul, Int.add_mul, Int.mul_add]
    have ht : q * a * (a * b) = a * a * (q * b) := by ac_rfl
    rw [ht]
  rw [h1, h2]
  simp only [Int.sub_eq_add_neg]
  have hc : q * q * (a * b) + -(a * a * (2 * q * b)) + a * a * (a * b) +
      (a * a * (2 * q * b) + -(a * a * (a * b))) =
      q * q * (a * b) + (-(a * a * (2 * q * b)) + a * a * (2 * q * b)) +
        (a * a * (a * b) + -(a * a * (a * b))) := by ac_rfl
  rw [hc, Int.add_left_neg, Int.add_right_neg, Int.add_zero, Int.add_zero]

theorem kishWindowNum_pos (a q b : Int) (hq : 0 < q) (ha : a <= q) (hb : 0 < b) :
    0 < kishWindowNum a q b := by
  dsimp [kishWindowNum]
  have h2q : a < 2 * q := by
    have hq2 : q < q + q := by
      have hs := Int.add_lt_add_left hq q
      rwa [Int.add_zero] at hs
    have h21 : (2 : Int) * q = q + q := by
      have ht : (2 : Int) = 1 + 1 := rfl
      rw [ht, Int.add_mul, Int.one_mul]
    rw [h21]
    exact Int.lt_of_le_of_lt ha hq2
  exact Int.mul_pos (Int.sub_pos.mpr h2q) hb

theorem kishWindowNum_monotone_batch (a q b1 b2 : Int) (ha : a <= 2 * q) (hb : b1 <= b2) :
    kishWindowNum a q b1 <= kishWindowNum a q b2 := by
  dsimp [kishWindowNum]
  exact Int.mul_le_mul_of_nonneg_left hb (Int.sub_nonneg.mpr ha)

theorem hartigan_empty_target_zero (na da2 : Int) :
    hartiganLhs na 0 da2 = 0 := by
  dsimp [hartiganLhs]
  rw [Int.zero_mul, Int.zero_mul]

theorem hartigan_singleton_source_zero (nb db2 : Int) :
    hartiganLhs 1 nb db2 = 0 := by
  dsimp [hartiganLhs]
  rw [Int.mul_zero, Int.zero_mul]

theorem hartigan_equal_sizes_strict (n d1 d2 : Int) (hn : 2 <= n) (hd : d1 < d2) (hd2 : 0 <= d2) :
    hartiganLhs n n d1 < hartiganRhs n n d2 := by
  dsimp [hartiganLhs, hartiganRhs]
  have hn0 : 0 <= n := Int.le_trans (by decide : (0 : Int) <= 2) hn
  have h1 : n * (n - 1) <= n * (n + 1) := by
    have hstep : n - 1 <= n + 1 := by
      have hsub1 : n - 1 <= n := by
        have hpos : 0 <= n - (n - 1) := by
          rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
          have ha : n + (-n + 1) = (n + -n) + 1 := by ac_rfl
          rw [ha, Int.add_right_neg, Int.zero_add]
          decide
        exact Int.sub_nonneg.mp hpos
      have hadd1 : n <= n + 1 := by
        have ha := Int.add_le_add_left (by decide : (0 : Int) <= 1) n
        rwa [Int.add_zero] at ha
      exact Int.le_trans hsub1 hadd1
    exact Int.mul_le_mul_of_nonneg_left hstep hn0
  have hn1 : 1 <= n - 1 := by
    have hsub := Int.sub_nonneg.mpr hn
    have heq : n - 2 + 1 = n - 1 := by
      rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
      have h21 : (-2 : Int) + 1 = -1 := by decide
      rw [Int.add_assoc, h21]
    have hs := Int.add_le_add_right hsub 1
    rwa [Int.zero_add, heq] at hs
  have hp : 0 < n * (n - 1) :=
    Int.mul_pos (Int.lt_of_lt_of_le (by decide : (0 : Int) < 2) hn) (Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hn1)
  have hlt1 : n * (n - 1) * d1 < n * (n - 1) * d2 := Int.mul_lt_mul_of_pos_left hd hp
  have hle2 : n * (n - 1) * d2 <= n * (n + 1) * d2 := Int.mul_le_mul_of_nonneg_right h1 hd2
  exact Int.lt_of_lt_of_le hlt1 hle2

theorem hartigan_weight_gap (n : Int) :
    n * (n + 1) - n * (n - 1) = 2 * n := by
  rw [Int.mul_add, Int.mul_sub, Int.mul_one]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  have ha : n * n + n + (-(n * n) + n) = (n * n + -(n * n)) + (n + n) := by ac_rfl
  rw [ha, Int.add_right_neg, Int.zero_add]
  have h21 : (2 : Int) = 1 + 1 := rfl
  rw [h21, Int.add_mul, Int.one_mul]

theorem participation_two_eigs_gap (l1 l2 : Int) :
    2 * (l1 * l1 + l2 * l2) - (l1 + l2) * (l1 + l2) = (l1 - l2) * (l1 - l2) := by
  have h21 : (2 : Int) = 1 + 1 := rfl
  rw [h21, Int.add_mul, Int.one_mul, Int.add_mul, Int.mul_add, Int.mul_add]
  rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm l2 l1]
  simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  have ha : l1 * l1 + l2 * l2 + (l1 * l1 + l2 * l2) +
      (-(l1 * l1) + -(l1 * l2) + (-(l1 * l2) + -(l2 * l2))) =
      (l1 * l1 + -(l1 * l1)) + (l2 * l2 + -(l2 * l2)) +
        (l1 * l1 + (-(l1 * l2) + (-(l1 * l2) + l2 * l2))) := by ac_rfl
  rw [ha, Int.add_right_neg, Int.add_right_neg, Int.zero_add, Int.zero_add]
  ac_rfl

theorem participation_two_eigs_le (l1 l2 : Int) :
    (l1 + l2) * (l1 + l2) <= 2 * (l1 * l1 + l2 * l2) := by
  have hgap := participation_two_eigs_gap l1 l2
  have hsq : ∀ t : Int, 0 <= t * t := fun t => by
    if ht : 0 <= t then
      exact Int.mul_nonneg ht ht
    else
      have hlt : t < 0 := Int.lt_of_not_ge ht
      have hsub : 0 <= 0 - t := Int.le_of_lt (Int.sub_pos.mpr hlt)
      have hneg : 0 <= -t := by simpa [Int.zero_sub] using hsub
      rw [← Int.neg_mul_neg t t]
      exact Int.mul_nonneg hneg hneg
  have hnn : 0 <= 2 * (l1 * l1 + l2 * l2) - (l1 + l2) * (l1 + l2) := by
    rw [hgap]
    exact hsq (l1 - l2)
  exact Int.sub_nonneg.mp hnn

theorem participation_isotropic_two (l : Int) :
    (l + l) * (l + l) = 2 * (l * l + l * l) := by
  have hgap := participation_two_eigs_gap l l
  rw [Int.sub_self, Int.mul_zero] at hgap
  exact (Int.sub_eq_zero.mp hgap).symm

theorem centroid_bias_var_nonneg (trSigma m : Int) (htr : 0 <= trSigma) (hm : 0 <= m) :
    0 <= trSigma * m :=
  Int.mul_nonneg htr hm

theorem effective_weight_nonneg (sqN qVal : Int) (hs : 0 <= sqN) (hq : 0 <= qVal) :
    0 <= sqN * qVal :=
  Int.mul_nonneg hs hq

theorem ema_weight_decay_sq_nonneg (q a : Int) :
    0 <= (q - a) * (q - a) := by
  let t := q - a
  if ht : 0 <= t then
    exact Int.mul_nonneg ht ht
  else
    have hlt : t < 0 := Int.lt_of_not_ge ht
    have hsub : 0 <= 0 - t := Int.le_of_lt (Int.sub_pos.mpr hlt)
    have hneg : 0 <= -t := by simpa [Int.zero_sub] using hsub
    rw [← Int.neg_mul_neg t t]
    exact Int.mul_nonneg hneg hneg

theorem kish_alpha_one_gives_batch (b : Int) :
    kishWindowNum 1 1 b = b := by
  dsimp [kishWindowNum]
  exact Int.one_mul b

theorem dead_cluster_zero_n_decays (q a n : Int) (ha : 0 <= a) (hn : 0 <= n) :
    emaNextNum q a n 0 <= q * n := by
  dsimp [emaNextNum]
  rw [Int.mul_zero, Int.add_zero]
  have hle : q - a <= q := by
    have hdiff : q - (q - a) = a := by
      rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
      have hb : q + (-q + a) = (q + -q) + a := by ac_rfl
      rw [hb, Int.add_right_neg, Int.zero_add]
    have hnn : 0 <= q - (q - a) := by rwa [hdiff]
    exact Int.sub_nonneg.mp hnn
  exact Int.mul_le_mul_of_nonneg_right hle hn

theorem one_minus_alpha_zero_batch (q a n : Int) :
    emaNextNum q a n 0 = (q - a) * n := by
  dsimp [emaNextNum]
  rw [Int.mul_zero, Int.add_zero]

end MovingAverageKMeansKish
