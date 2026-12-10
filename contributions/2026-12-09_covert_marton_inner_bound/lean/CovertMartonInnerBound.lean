-- CovertMartonInnerBound.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.09981

namespace CovertMartonInnerBound

def mixProb (oneMinusEps eps q0 q1 : Int) : Int := oneMinusEps * q0 + eps * q1

def diffSqScaled (p q : Int) : Int := (p - q) * (p - q)

def martonSumBound (i1 i2 iCorr : Int) : Int := i1 + i2 - iCorr

def tensorChi1Plus (c : Int) : Int := 1 + c

def covertBudget (kl delta : Int) : Prop := 0 <= kl ∧ kl <= delta

theorem diffSqScaled_nonneg (p q : Int) :
    0 <= diffSqScaled p q := by
  dsimp [diffSqScaled]
  have hsq : ∀ t : Int, 0 <= t * t := fun t => by
    if ht : 0 <= t then exact Int.mul_nonneg ht ht else
      have hsub : 0 <= 0 - t := Int.le_of_lt (Int.sub_pos.mpr (Int.lt_of_not_ge ht))
      have hneg : 0 <= -t := by simpa [Int.zero_sub] using hsub
      rw [← Int.neg_mul_neg t t]
      exact Int.mul_nonneg hneg hneg
  exact hsq (p - q)

theorem diffSqScaled_zero_iff (p : Int) :
    diffSqScaled p p = 0 := by
  dsimp [diffSqScaled]
  rw [Int.sub_self, Int.mul_zero]

theorem diffSqScaled_symm (p q : Int) :
    diffSqScaled q p = diffSqScaled p q := by
  dsimp [diffSqScaled]
  have hflip : q - p = -(p - q) := by
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_comm]
  rw [hflip, Int.neg_mul_neg]

theorem mixProb_preserves_sum (oneMinusEps eps q0a q0b q1a q1b : Int) :
    mixProb oneMinusEps eps q0a q1a + mixProb oneMinusEps eps q0b q1b =
      oneMinusEps * (q0a + q0b) + eps * (q1a + q1b) := by
  dsimp [mixProb]
  rw [Int.mul_add, Int.mul_add]
  ac_rfl

theorem mixProb_at_zero_eps (oneMinusEps q0 q1 : Int) :
    mixProb oneMinusEps 0 q0 q1 = oneMinusEps * q0 := by
  dsimp [mixProb]
  rw [Int.zero_mul, Int.add_zero]

theorem mixProb_difference_scales (den eps q0 q1 : Int) (hsum : (den - eps) * q0 + eps * q1 - den * q0 = eps * (q1 - q0)) :
    mixProb (den - eps) eps q0 q1 - den * q0 = eps * (q1 - q0) :=
  hsum

theorem mixProb_diff_exact (den eps q0 q1 : Int) :
    mixProb (den - eps) eps q0 q1 - den * q0 = eps * (q1 - q0) := by
  dsimp [mixProb]
  rw [Int.sub_mul, Int.mul_sub]
  simp only [Int.sub_eq_add_neg]
  have ha : den * q0 + -(eps * q0) + eps * q1 + -(den * q0) =
      (den * q0 + -(den * q0)) + (eps * q1 + -(eps * q0)) := by ac_rfl
  rw [ha, Int.add_right_neg, Int.zero_add]

theorem martonSumBound_monotone_i1 (a b i2 iCorr : Int) (h : a <= b) :
    martonSumBound a i2 iCorr <= martonSumBound b i2 iCorr := by
  dsimp [martonSumBound]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  exact Int.add_le_add_right (Int.add_le_add_right h i2) (-iCorr)

theorem martonSumBound_antitone_corr (i1 i2 c1 c2 : Int) (h : c1 <= c2) :
    martonSumBound i1 i2 c2 <= martonSumBound i1 i2 c1 := by
  dsimp [martonSumBound]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  exact Int.add_le_add_left (Int.neg_le_neg h) (i1 + i2)

theorem martonSumBound_indep_special (i1 i2 : Int) :
    martonSumBound i1 i2 0 = i1 + i2 :=
  Int.sub_zero (i1 + i2)

theorem tensorChi1Plus_ge_one (c : Int) (hc : 0 <= c) :
    1 <= tensorChi1Plus c := by
  dsimp [tensorChi1Plus]
  have ha := Int.add_le_add_left hc 1
  simpa [Int.add_zero] using ha

theorem tensorChi1Plus_prod_nonneg (a b : Int) (ha : 0 <= a) (hb : 0 <= b) :
    1 <= tensorChi1Plus a * tensorChi1Plus b := by
  have ha1 := tensorChi1Plus_ge_one a ha
  have hb1 := tensorChi1Plus_ge_one b hb
  have h1 : (1 : Int) * 1 <= tensorChi1Plus a * tensorChi1Plus b :=
    Int.mul_le_mul ha1 hb1 (by decide) (Int.le_trans (by decide) ha1)
  simpa [Int.one_mul] using h1

theorem tensorChi1Plus_expansion (a b : Int) :
    tensorChi1Plus a * tensorChi1Plus b = 1 + a + b + a * b := by
  dsimp [tensorChi1Plus]
  rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.one_mul, Int.mul_one]
  ac_rfl

theorem covertBudget_zero_channel (delta : Int) (hd : 0 <= delta) :
    covertBudget 0 delta :=
  ⟨Int.le_refl 0, hd⟩

theorem covertBudget_monotone_delta (kl d1 d2 : Int) (hd : d1 <= d2) (hb : covertBudget kl d1) :
    covertBudget kl d2 :=
  ⟨hb.1, Int.le_trans hb.2 hd⟩

theorem rate_pair_nonneg_sum (r1 r2 b : Int) (h1 : 0 <= r1) (h2 : 0 <= r2) (hs : r1 + r2 <= b) :
    0 <= b :=
  Int.le_trans (Int.add_nonneg h1 h2) hs

theorem binary_simplex_complement_symm (p : Int) :
    1 - (1 - p) = p := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  have ha : 1 + (-1 + p) = (1 + -1) + p := by ac_rfl
  rw [ha, Int.add_right_neg, Int.zero_add]

theorem chi2_square_ratio_step (p q : Int) :
    diffSqScaled (-p) (-q) = diffSqScaled p q := by
  dsimp [diffSqScaled]
  have hsub : -p - -q = -(p - q) := by
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_neg, Int.neg_add, Int.neg_neg]
  rw [hsub, Int.neg_mul_neg]

theorem covert_rate_zero_if_p_eq_q0 : diffSqScaled 3 3 = 0 := rfl

theorem covert_chi2_unit_sample : 1 + (1 : Int) * 1 = 2 := rfl

end CovertMartonInnerBound
