-- Auto-verified pure Init Lean 4.36.0 artifact (zero Mathlib, zero sorry, zero Classical.choice).

namespace BaryonStoppingCumulants

def kappa1Num (a d bs : Int) : Int := bs * a * d

def kappa2Num (a d bs : Int) : Int := bs * a * (d - a)

def kappa3Num (a d bs : Int) : Int := bs * a * (d - a) * (d - 2 * a)

def kappa4Num (a d bs : Int) : Int :=
  bs * a * (d - a) * (d * d - 6 * a * (d - a))

theorem kappa2_nonneg (a d bs : Int) (hbs : 0 <= bs) (ha0 : 0 <= a) (had : a <= d) :
    0 <= kappa2Num a d bs := by
  unfold kappa2Num
  exact Int.mul_nonneg (Int.mul_nonneg hbs ha0) (Int.sub_nonneg.mpr had)

theorem kappa2_zero_at_zero (d bs : Int) :
    kappa2Num 0 d bs = 0 := by
  unfold kappa2Num
  rw [Int.mul_zero, Int.zero_mul]

theorem kappa2_zero_at_full_stop (d bs : Int) :
    kappa2Num d d bs = 0 := by
  unfold kappa2Num
  rw [Int.sub_self, Int.mul_zero]

theorem kappa2_symmetry (a d bs : Int) :
    kappa2Num (d - a) d bs = kappa2Num a d bs := by
  unfold kappa2Num
  have hsub : d - (d - a) = a := by
    have s1 : d - a = d + -a := Int.sub_eq_add_neg
    have s2 : d - (d + -a) = d + -(d + -a) := Int.sub_eq_add_neg
    have s3 : -(d + -a) = -d + -(-a) := Int.neg_add
    rw [s1, s2, s3, Int.neg_neg, ← Int.add_assoc, Int.add_right_neg, Int.zero_add]
  rw [hsub, Int.mul_assoc bs (d - a) a, Int.mul_comm (d - a) a, ← Int.mul_assoc]

theorem kappa3_zero_at_midpoint (a bs : Int) :
    kappa3Num a (2 * a) bs = 0 := by
  unfold kappa3Num
  rw [Int.sub_self, Int.mul_zero]

theorem kappa3_antisymmetric (a d bs : Int) :
    kappa3Num (d - a) d bs = -(kappa3Num a d bs) := by
  unfold kappa3Num
  have h1 : d - (d - a) = a := by
    have s1 : d - a = d + -a := Int.sub_eq_add_neg
    have s2 : d - (d + -a) = d + -(d + -a) := Int.sub_eq_add_neg
    have s3 : -(d + -a) = -d + -(-a) := Int.neg_add
    rw [s1, s2, s3, Int.neg_neg, ← Int.add_assoc, Int.add_right_neg, Int.zero_add]
  have h2 : d - 2 * (d - a) = -(d - 2 * a) := by
    have s1 : d - a = d + -a := Int.sub_eq_add_neg
    have s2 : d - 2 * (d + -a) = d + -(2 * (d + -a)) := Int.sub_eq_add_neg
    have s3 : -(d - 2 * a) = -(d + -(2 * a)) := by rw [Int.sub_eq_add_neg]
    rw [s1, s2, s3, Int.neg_add, Int.neg_neg, Int.mul_add, Int.mul_neg, Int.neg_add,
      Int.neg_neg, Int.two_mul d, Int.two_mul a, Int.neg_add,
      Int.add_assoc (-d) (-d) (a + a), ← Int.add_assoc d (-d) (-d + (a + a)),
      Int.add_right_neg, Int.zero_add]
  rw [h1, h2, Int.mul_neg, Int.mul_assoc bs (d - a) a, Int.mul_comm (d - a) a,
    ← Int.mul_assoc bs a (d - a), Int.neg_mul_eq_mul_neg]

theorem kappa2_quarter_bound (a d : Int) :
    4 * (a * (d - a)) <= d * d := by

  have sq_nonneg : ∀ t : Int, 0 <= t * t := by
    intro t
    cases Int.le_total 0 t with
    | inl h => exact Int.mul_nonneg h h
    | inr h =>
        have hn : 0 <= -t := Int.neg_nonneg_of_nonpos h
        have hsq : (-t) * (-t) = t * t := Int.neg_mul_neg t t
        rw [← hsq]
        exact Int.mul_nonneg hn hn

  have hd : d * d - 4 * (a * (d - a)) = (d - 2 * a) * (d - 2 * a) := by
    have hR : (d - 2 * a) * (d - 2 * a) = d * d + 4 * a * a - 4 * a * d := by
      have s1 : d - 2 * a = d + -(2 * a) := Int.sub_eq_add_neg
      have hsq : (-(2 * a)) * (-(2 * a)) = (2 * a) * (2 * a) := Int.neg_mul_neg _ _
      rw [s1, Int.add_mul, Int.mul_add, Int.mul_add, hsq, Int.neg_mul, Int.mul_neg]
      have h4a : (2 * a) * (2 * a) = 4 * a * a := by
        have h22 : (4 : Int) = 2 * 2 := by decide
        rw [h22]; simp only [Int.mul_left_comm, Int.mul_comm]
      have h4d : d * (2 * a) + (2 * a) * d = 4 * a * d := by
        rw [Int.mul_comm d (2 * a), ← Int.two_mul ((2 * a) * d)]
        have h22 : (4 : Int) = 2 * 2 := by decide
        rw [h22]; simp only [Int.mul_left_comm, Int.mul_comm]
      have hs : d * d + 4 * a * a - 4 * a * d = d * d + 4 * a * a + -(4 * a * d) := Int.sub_eq_add_neg
      have hnegsum : -(d * (2 * a)) + -((2 * a) * d) = -(4 * a * d) := by
        rw [← Int.neg_add, h4d]
      rw [h4a, hs, Int.add_assoc (d * d) (-(d * (2 * a))) (-(2 * a * d) + 4 * a * a),
        ← Int.add_assoc (-(d * (2 * a))) (-(2 * a * d)) (4 * a * a),
        hnegsum, Int.add_comm (-(4 * a * d)) (4 * a * a), ← Int.add_assoc]
    have hL : d * d - 4 * (a * (d - a)) = d * d + 4 * a * a - 4 * a * d := by
      have s1 : d - a = d + -a := Int.sub_eq_add_neg
      have s2 : d * d - 4 * (a * (d + -a)) = d * d + -(4 * (a * (d + -a))) := Int.sub_eq_add_neg
      have s3 : d * d + 4 * a * a - 4 * a * d = d * d + 4 * a * a + -(4 * a * d) := Int.sub_eq_add_neg
      rw [s1, s2, s3, Int.mul_add, Int.mul_neg, Int.mul_add, Int.mul_neg, Int.neg_add, Int.neg_neg]
      simp only [Int.mul_assoc, Int.mul_left_comm, Int.mul_comm, Int.add_assoc, Int.add_comm]
    rw [hL, hR]
  exact Int.sub_nonneg.mp (by rw [hd]; exact sq_nonneg (d - 2 * a))

theorem kappa4_negative_at_midpoint (a bs : Int) (ha : 0 < a) (hbs : 0 < bs) :
    kappa4Num a (2 * a) bs < 0 := by
  unfold kappa4Num
  have hd : 2 * a - a = a := by rw [Int.two_mul a, Int.add_sub_cancel]
  have hcur : (2 * a) * (2 * a) - 6 * a * a = -(2 * (a * a)) := by
    have h4 : (2 * a) * (2 * a) = 4 * (a * a) := by
      have f : (4 : Int) = 2 * 2 := by decide
      rw [f]; simp only [Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
    have h6 : 6 * a * a = 6 * (a * a) := Int.mul_assoc 6 a a
    rw [h4, h6]
    have hdiff : 4 * (a * a) - 6 * (a * a) = (4 - 6) * (a * a) := (Int.sub_mul 4 6 (a * a)).symm
    have h46 : (4 : Int) - 6 = -2 := by decide
    rw [hdiff, h46, Int.neg_mul]
  rw [hd]
  rw [hcur, Int.mul_neg]
  have hpos : 0 < bs * a * a * (2 * (a * a)) :=
    Int.mul_pos (Int.mul_pos (Int.mul_pos hbs ha) ha)
      (Int.mul_pos (by decide : (0 : Int) < 2) (Int.mul_pos ha ha))
  have hz : 0 < 0 - (-(bs * a * a * (2 * (a * a)))) := by
    rw [Int.zero_sub, Int.neg_neg]
    exact hpos
  exact Int.sub_pos.mp hz

theorem kappa1_additive_in_bs (a d b1 b2 : Int) :
    kappa1Num a d (b1 + b2) = kappa1Num a d b1 + kappa1Num a d b2 := by
  unfold kappa1Num
  simp only [Int.add_mul]

theorem kappa2_additive_in_bs (a d b1 b2 : Int) :
    kappa2Num a d (b1 + b2) = kappa2Num a d b1 + kappa2Num a d b2 := by
  unfold kappa2Num
  simp only [Int.add_mul]

theorem kappa3_additive_in_bs (a d b1 b2 : Int) :
    kappa3Num a d (b1 + b2) = kappa3Num a d b1 + kappa3Num a d b2 := by
  unfold kappa3Num
  simp only [Int.add_mul]

theorem kappa4_additive_in_bs (a d b1 b2 : Int) :
    kappa4Num a d (b1 + b2) = kappa4Num a d b1 + kappa4Num a d b2 := by
  unfold kappa4Num
  simp only [Int.add_mul]

theorem kappa1_le_bs (a d bs : Int) (hbs : 0 <= bs) (hd : 0 <= d) (had : a <= d) :
    kappa1Num a d bs <= bs * d * d := by
  unfold kappa1Num
  exact Int.mul_le_mul_of_nonneg_right (Int.mul_le_mul_of_nonneg_left had hbs) hd

def pairKappa2 (pbar ap dp : Int) : Int := 2 * pbar * (dp - ap)

theorem pair_kappa2_nonneg (pbar ap dp : Int) (hp : 0 <= pbar) (ha : ap <= dp) :
    0 <= pairKappa2 pbar ap dp := by
  unfold pairKappa2
  exact Int.mul_nonneg (Int.mul_nonneg (by decide : (0 : Int) <= 2) hp) (Int.sub_nonneg.mpr ha)

def deconfinementMix (fq df kb kq : Int) : Int := (df - fq) * kb + fq * kq

theorem mix_pure_baryon (df kb kq : Int) :
    deconfinementMix 0 df kb kq = df * kb := by
  unfold deconfinementMix
  rw [Int.sub_zero, Int.zero_mul, Int.add_zero]

theorem mix_pure_quark (df kb kq : Int) :
    deconfinementMix df df kb kq = df * kq := by
  unfold deconfinementMix
  rw [Int.sub_self, Int.zero_mul, Int.zero_add]

theorem mix_monotone_in_fq (fq1 fq2 df kb kq : Int) (hf : fq1 <= fq2) (hk : kb <= kq) :
    deconfinementMix fq1 df kb kq <= deconfinementMix fq2 df kb kq := by
  unfold deconfinementMix
  have hd : ((df - fq2) * kb + fq2 * kq) - ((df - fq1) * kb + fq1 * kq) =
      (fq2 - fq1) * (kq - kb) := by
    have s1 : df - fq2 = df + -fq2 := Int.sub_eq_add_neg
    have s2 : df - fq1 = df + -fq1 := Int.sub_eq_add_neg
    have s3 : ((df + -fq2) * kb + fq2 * kq) - ((df + -fq1) * kb + fq1 * kq) =
        ((df + -fq2) * kb + fq2 * kq) + -((df + -fq1) * kb + fq1 * kq) := Int.sub_eq_add_neg
    have s4 : (fq2 - fq1) * (kq - kb) = (fq2 + -fq1) * (kq + -kb) := by
      rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
    rw [s1, s2, s3, s4]
    simp only [Int.neg_add, Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg, Int.neg_neg,
      Int.add_assoc, Int.add_left_comm, Int.add_comm]
    rw [← Int.add_assoc (-(fq1 * kq)) (-(fq2 * kb)) (-(df * kb)),
      Int.add_comm (-(fq1 * kq) + -(fq2 * kb)) (-(df * kb)),
      Int.add_comm (df * kb) (-(df * kb) + (-(fq1 * kq) + -(fq2 * kb))),
      Int.add_assoc (-(df * kb)) (-(fq1 * kq) + -(fq2 * kb)) (df * kb),
      Int.add_comm (-(df * kb)) ((-(fq1 * kq) + -(fq2 * kb)) + df * kb),
      Int.add_assoc (-(fq1 * kq) + -(fq2 * kb)) (df * kb) (-(df * kb)),
      Int.add_right_neg, Int.add_zero]
  exact Int.sub_nonneg.mp (by rw [hd]; exact Int.mul_nonneg (Int.sub_nonneg.mpr hf) (Int.sub_nonneg.mpr hk))

theorem mix_between_bounds (fq df kb kq : Int)
    (hf0 : 0 <= fq) (hfd : fq <= df) (hk : kb <= kq) :
    df * kb <= deconfinementMix fq df kb kq ∧ deconfinementMix fq df kb kq <= df * kq := by
  constructor
  · rw [← mix_pure_baryon df kb kq]
    exact mix_monotone_in_fq 0 fq df kb kq hf0 hk
  · rw [← mix_pure_quark df kb kq]
    exact mix_monotone_in_fq fq df df kb kq hfd hk

theorem kappa3_monotone_in_bs (a d b1 b2 : Int)
    (ha0 : 0 <= a) (had : a <= d) (ha2 : 2 * a <= d) (hb : b1 <= b2) :
    kappa3Num a d b1 <= kappa3Num a d b2 := by
  unfold kappa3Num
  have h1 : 0 <= (d - a) := Int.sub_nonneg.mpr had
  have h2 : 0 <= (d - 2 * a) := Int.sub_nonneg.mpr ha2
  have hb1 : b1 * a <= b2 * a := Int.mul_le_mul_of_nonneg_right hb ha0
  have hb2 : b1 * a * (d - a) <= b2 * a * (d - a) := Int.mul_le_mul_of_nonneg_right hb1 h1
  exact Int.mul_le_mul_of_nonneg_right hb2 h2

theorem kappa_midpoint_concrete :
    kappa4Num 1 2 24 = -48 := by
  decide

end BaryonStoppingCumulants
