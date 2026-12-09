-- Auto-verified pure Init Lean 4.36.0 artifact (zero Mathlib, zero sorry, zero Classical.choice).

namespace DsMlaaScaleResolution

def logPromptMean (lp l : Int) : Int := lp - l

def logDsMean (b kappa l : Int) : Int := b - kappa * l

def dsSystemDet (kappa : Int) : Int := -kappa

theorem det_nonzero_of_pos_kappa (kappa : Int) (hk : 0 < kappa) :
    dsSystemDet kappa < 0 := by
  unfold dsSystemDet
  have hz : 0 < 0 - (-kappa) := by
    rw [Int.zero_sub, Int.neg_neg]
    exact hk
  exact Int.sub_pos.mp hz

theorem prompt_recovery_identity (lp l : Int) :
    logPromptMean lp l + l = lp := by
  unfold logPromptMean
  exact Int.sub_add_cancel lp l

theorem scale_ambiguity_when_unit_kappa (lp l shift : Int) :
    logPromptMean (lp + shift) (l + shift) = logPromptMean lp l := by
  unfold logPromptMean
  have h1 : (lp + shift) - (l + shift) = (lp + shift) + -(l + shift) := Int.sub_eq_add_neg
  have h2 : lp - l = lp + -l := Int.sub_eq_add_neg
  rw [h1, h2, Int.neg_add, Int.add_assoc lp shift (-l + -shift),
    Int.add_left_comm shift (-l) (-shift), Int.add_right_neg shift, Int.add_zero]

theorem ds_shift_breaks_scale_ambiguity (b kappa l shift : Int) :
    logDsMean (b + shift) kappa (l + shift) - logDsMean b kappa l = (1 - kappa) * shift := by
  unfold logDsMean
  have hs : (1 - kappa) * shift = shift - kappa * shift := by
    rw [Int.sub_mul, Int.one_mul]
  rw [hs, Int.mul_add]
  have s1 : (b + shift) - (kappa * l + kappa * shift) =
      (b + shift) + -(kappa * l + kappa * shift) := Int.sub_eq_add_neg
  have s2 : b - kappa * l = b + -(kappa * l) := Int.sub_eq_add_neg
  have s3 : ((b + shift) + -(kappa * l + kappa * shift)) - (b + -(kappa * l)) =
      (b + shift + -(kappa * l + kappa * shift)) + -(b + -(kappa * l)) := Int.sub_eq_add_neg
  have s4 : shift - kappa * shift = shift + -(kappa * shift) := Int.sub_eq_add_neg
  rw [s1, s2, s3, s4, Int.neg_add, Int.neg_add, Int.neg_neg]
  simp only [Int.add_assoc, Int.add_left_comm, Int.add_comm]
  rw [Int.add_left_comm (-b) (-(kappa * l)) (-(kappa * shift)),
    ← Int.add_assoc (kappa * l) (-(kappa * l)) (-b + -(kappa * shift)),
    Int.add_right_neg, Int.zero_add,
    Int.add_left_comm shift (-b) (-(kappa * shift)),
    ← Int.add_assoc b (-b) (shift + -(kappa * shift)),
    Int.add_right_neg, Int.zero_add]

theorem ds_shift_nonzero_when_kappa_gt_one (kappa shift : Int)
    (hk : 1 < kappa) (hs : 0 < shift) :
    (1 - kappa) * shift < 0 := by
  have hkneg : 0 < kappa - 1 := Int.sub_pos.mpr hk
  have hpos : 0 < (kappa - 1) * shift := Int.mul_pos hkneg hs
  have hrel : 0 - (1 - kappa) * shift = (kappa - 1) * shift := by
    rw [Int.zero_sub, ← Int.neg_mul]
    have hn : -(1 - kappa) = kappa - 1 := by
      rw [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.sub_eq_add_neg, Int.add_comm]
    rw [hn]
  exact Int.sub_pos.mp (by rw [hrel]; exact hpos)

theorem survival_split_additivity (lLeft lRight : Int) :
    logPromptMean (logPromptMean 0 lLeft) lRight = logPromptMean 0 (lLeft + lRight) := by
  unfold logPromptMean
  rw [Int.zero_sub, Int.zero_sub, Int.sub_eq_add_neg, Int.neg_add]

theorem attenuation_linearity (l1 l2 kappa : Int) :
    kappa * (l1 + l2) = kappa * l1 + kappa * l2 := Int.mul_add kappa l1 l2

theorem attenuation_nonneg (l mu : Int) (hl : 0 <= l) (hm : 0 <= mu) :
    0 <= l * mu := Int.mul_nonneg hl hm

theorem log_prompt_monotone_in_activity (lp1 lp2 l : Int) (h : lp1 <= lp2) :
    logPromptMean lp1 l <= logPromptMean lp2 l := by
  unfold logPromptMean
  have e1 : lp1 - l = lp1 + -l := Int.sub_eq_add_neg
  have e2 : lp2 - l = lp2 + -l := Int.sub_eq_add_neg
  rw [e1, e2]
  exact Int.add_le_add_right h (-l)

theorem log_prompt_antitone_in_atten (lp l1 l2 : Int) (h : l1 <= l2) :
    logPromptMean lp l2 <= logPromptMean lp l1 := by
  unfold logPromptMean
  have e1 : lp - l2 = lp + -l2 := Int.sub_eq_add_neg
  have e2 : lp - l1 = lp + -l1 := Int.sub_eq_add_neg
  rw [e1, e2]
  exact Int.add_le_add_left (Int.neg_le_neg h) lp

theorem log_ds_antitone_in_atten (b kappa l1 l2 : Int) (hk : 0 <= kappa) (h : l1 <= l2) :
    logDsMean b kappa l2 <= logDsMean b kappa l1 := by
  unfold logDsMean
  have e1 : b - kappa * l2 = b + -(kappa * l2) := Int.sub_eq_add_neg
  have e2 : b - kappa * l1 = b + -(kappa * l1) := Int.sub_eq_add_neg
  rw [e1, e2]
  exact Int.add_le_add_left (Int.neg_le_neg (Int.mul_le_mul_of_nonneg_left h hk)) b

def forwardResidual (lp l y ds b kappa : Int) : Int :=
  (logPromptMean lp l - y) + (logDsMean b kappa l - ds)

theorem residual_vanishes_at_exact_solution (l k y b : Int) :
    forwardResidual (y + l) l y (b - k * l) b k = 0 := by
  unfold forwardResidual logPromptMean logDsMean
  rw [Int.add_sub_cancel, Int.sub_self, Int.sub_self, Int.add_zero]

def promptBackprojSum (h1 h2 l1 l2 : Int) : Int := h1 * l1 + h2 * l2

theorem identifiability_zero_kernel (h1 h2 : Int) :
    promptBackprojSum h1 h2 0 0 = 0 := by
  unfold promptBackprojSum
  rw [Int.mul_zero, Int.mul_zero, Int.add_zero]

theorem backproj_monotone (h1 h2 a1 a2 b1 b2 : Int)
    (hh1 : 0 <= h1) (hh2 : 0 <= h2) (ha : a1 <= a2) (hb : b1 <= b2) :
    promptBackprojSum h1 h2 a1 b1 <= promptBackprojSum h1 h2 a2 b2 := by
  unfold promptBackprojSum
  exact Int.add_le_add (Int.mul_le_mul_of_nonneg_left ha hh1) (Int.mul_le_mul_of_nonneg_left hb hh2)

theorem scale_multiplier_uniqueness (kappa l1 l2 b : Int)
    (hk : 0 < kappa) (heq : logDsMean b kappa l1 = logDsMean b kappa l2) :
    l1 = l2 := by
  unfold logDsMean at heq
  have h1 : kappa * l1 = kappa * l2 := by
    have ha := congrArg (fun t => b - t) heq
    have c1 : ∀ x : Int, b - (b - x) = x := by
      intro x
      have s1 : b - x = b + -x := Int.sub_eq_add_neg
      have s2 : b - (b + -x) = b + -(b + -x) := Int.sub_eq_add_neg
      rw [s1, s2, Int.neg_add, Int.neg_neg, ← Int.add_assoc, Int.add_right_neg, Int.zero_add]
    rw [c1 (kappa * l1), c1 (kappa * l2)] at ha
    exact ha
  have hdiff : kappa * (l1 - l2) = 0 := by
    rw [Int.mul_sub, h1, Int.sub_self]
  cases Int.mul_eq_zero.mp hdiff with
  | inl hkz => exact False.elim ((Int.ne_of_gt hk) hkz)
  | inr hlz => exact Int.sub_eq_zero.mp hlz

theorem ds_linear_in_background (b1 b2 kappa l : Int) :
    logDsMean (b1 + b2) kappa l - logDsMean b1 kappa l = b2 := by
  unfold logDsMean
  have h1 : (b1 + b2) - kappa * l = (b1 - kappa * l) + b2 := by
    have s1 : (b1 + b2) - kappa * l = b1 + b2 + -(kappa * l) := Int.sub_eq_add_neg
    have s2 : b1 - kappa * l = b1 + -(kappa * l) := Int.sub_eq_add_neg
    rw [s1, s2, Int.add_assoc, Int.add_comm b2 (-(kappa * l)), ← Int.add_assoc]
  rw [h1, Int.add_comm (b1 - kappa * l) b2, Int.add_sub_cancel]

theorem crosstalk_norm_bound (a b : Int) (ha : 0 <= a) (hb : 0 <= b) :
    0 <= a + b := Int.add_nonneg ha hb

theorem ds_scale_kappa_greater_unity_check (k : Int) (hk : 1 < k) :
    0 < k - 1 := Int.sub_pos.mpr hk

theorem water_attenuation_ratio_gap :
    10 * 14 - 10 * 10 = 40 := by
  decide

theorem concrete_ds_mlaa_ray :
    logPromptMean 5 2 = 3 ∧ logDsMean 20 7 2 = 6 := by
  decide

end DsMlaaScaleResolution
