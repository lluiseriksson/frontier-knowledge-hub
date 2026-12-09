/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11022
  Jing et al. — State-Assisted Guidance Visual RL InfoNCE & Representation Loss Split
  (20 theorems, Init-only).
-/

namespace StateGuidedInfonceBound

def sumExp3 (s1 s2 s3 : Int) : Int := s1 + s2 + s3

def negTail3 (s2 s3 : Int) : Int := s2 + s3

def miEstimate (logN nce : Int) : Int := logN - nce

def branchLoss (dyn rew : Int) : Int := dyn + rew

def reprLoss (nce dynO rewO dynS rewS : Int) : Int :=
  nce + branchLoss dynO rewO + branchLoss dynS rewS

theorem sumExp3_split (s1 s2 s3 : Int) : sumExp3 s1 s2 s3 = s1 + negTail3 s2 s3 := by
  unfold sumExp3 negTail3
  exact Int.add_assoc s1 s2 s3

theorem pos_le_sumExp3 {s1 s2 s3 : Int} (h2 : 0 <= s2) (h3 : 0 <= s3) :
    s1 <= sumExp3 s1 s2 s3 := by
  rw [sumExp3_split]
  have h := Int.add_le_add_left (Int.add_nonneg h2 h3) s1
  rw [Int.add_zero] at h
  exact h

theorem negTail_le_sumExp3 {s1 s2 s3 : Int} (h1 : 0 <= s1) :
    negTail3 s2 s3 <= sumExp3 s1 s2 s3 := by
  rw [sumExp3_split]
  have h := Int.add_le_add_right h1 (negTail3 s2 s3)
  rw [Int.zero_add] at h
  exact h

theorem sumExp3_nonneg {s1 s2 s3 : Int} (h1 : 0 <= s1) (h2 : 0 <= s2) (h3 : 0 <= s3) :
    0 <= sumExp3 s1 s2 s3 :=
  Int.le_trans h1 (pos_le_sumExp3 h2 h3)

theorem sumExp3_sub_pos (s1 s2 s3 : Int) : sumExp3 s1 s2 s3 - s1 = negTail3 s2 s3 := by
  rw [sumExp3_split, Int.add_comm s1 (negTail3 s2 s3), Int.add_sub_cancel]

theorem sumExp3_perm23 (s1 s2 s3 : Int) : sumExp3 s1 s3 s2 = sumExp3 s1 s2 s3 := by
  rw [sumExp3_split, sumExp3_split]
  unfold negTail3
  rw [Int.add_comm s3 s2]

theorem sumExp3_uniform (s : Int) : sumExp3 s s s = 3 * s := by
  unfold sumExp3
  have h3 : (3 : Int) = 1 + 2 := rfl
  rw [h3, Int.add_mul 1 2 s, Int.one_mul s, Int.two_mul s, <- Int.add_assoc s s s]

theorem uniform_beats_gap (s1 s2 s3 : Int) :
    3 * s1 - sumExp3 s1 s2 s3 = (s1 - s2) + (s1 - s3) := by
  unfold sumExp3
  have h3 : 3 * s1 = s1 + s1 + s1 := by
    have h2 : (3 : Int) = 1 + 2 := rfl
    rw [h2, Int.add_mul 1 2 s1, Int.one_mul s1, Int.two_mul s1, <- Int.add_assoc s1 s1 s1]
  rw [h3, @Int.sub_eq_add_neg (s1 + s1 + s1) (s1 + s2 + s3)]
  rw [@Int.neg_add (s1 + s2) s3, @Int.neg_add s1 s2]
  rw [Int.add_assoc (s1 + s1) s1 (-s1 + -s2 + -s3), Int.add_assoc (-s1) (-s2) (-s3)]
  rw [<- Int.add_assoc s1 (-s1) (-s2 + -s3), Int.add_right_neg, Int.zero_add]
  rw [@Int.sub_eq_add_neg s1 s2, @Int.sub_eq_add_neg s1 s3]
  rw [Int.add_assoc s1 s1 (-s2 + -s3), Int.add_comm s1 (-s2 + -s3), Int.add_assoc (-s2) (-s3) s1]
  rw [Int.add_comm (-s3) s1, <- Int.add_assoc s1 (-s2) (s1 + -s3)]

theorem uniform_beats_of_dominance {s1 s2 s3 : Int} (h2 : s2 <= s1) (h3 : s3 <= s1) :
    sumExp3 s1 s2 s3 <= 3 * s1 := by
  apply Int.le_of_sub_nonneg
  rw [uniform_beats_gap]
  exact Int.add_nonneg (Int.sub_nonneg_of_le h2) (Int.sub_nonneg_of_le h3)

theorem sumExp3_scale (k s1 s2 s3 : Int) :
    sumExp3 (k * s1) (k * s2) (k * s3) = k * sumExp3 s1 s2 s3 := by
  unfold sumExp3
  rw [<- Int.mul_add k s1 s2, <- Int.mul_add k (s1 + s2) s3]

theorem miEstimate_conservation (logN nce : Int) : miEstimate logN nce + nce = logN := by
  unfold miEstimate
  exact Int.sub_add_cancel logN nce

theorem miEstimate_zero_uniform (logN : Int) : miEstimate logN logN = 0 := by
  unfold miEstimate
  exact Int.sub_self logN

theorem miEstimate_nonneg_of_le {logN nce : Int} (h : nce <= logN) : 0 <= miEstimate logN nce :=
  Int.sub_nonneg_of_le h

theorem miEstimate_anti_nce {logN n1 n2 : Int} (h : n1 <= n2) :
    miEstimate logN n2 <= miEstimate logN n1 :=
  Int.sub_le_sub_left h logN

theorem miEstimate_mono_logN {l1 l2 nce : Int} (h : l1 <= l2) :
    miEstimate l1 nce <= miEstimate l2 nce :=
  Int.sub_le_sub_right h nce

theorem reprLoss_ge_nce {nce dynO rewO dynS rewS : Int}
    (ho1 : 0 <= dynO) (ho2 : 0 <= rewO) (hs1 : 0 <= dynS) (hs2 : 0 <= rewS) :
    nce <= reprLoss nce dynO rewO dynS rewS := by
  unfold reprLoss branchLoss
  have h1 := Int.add_le_add_left (Int.add_nonneg ho1 ho2) nce
  rw [Int.add_zero] at h1
  have h2 := Int.add_le_add_left (Int.add_nonneg hs1 hs2) (nce + (dynO + rewO))
  rw [Int.add_zero] at h2
  exact Int.le_trans h1 h2

theorem reprLoss_ge_obs {nce dynO rewO dynS rewS : Int}
    (hn : 0 <= nce) (hs1 : 0 <= dynS) (hs2 : 0 <= rewS) :
    branchLoss dynO rewO <= reprLoss nce dynO rewO dynS rewS := by
  unfold reprLoss
  have h1 := Int.add_le_add_right hn (branchLoss dynO rewO)
  rw [Int.zero_add] at h1
  have h2 := Int.add_le_add_left (Int.add_nonneg hs1 hs2) (nce + branchLoss dynO rewO)
  rw [Int.add_zero] at h2
  exact Int.le_trans h1 h2

theorem reprLoss_ge_state {nce dynO rewO dynS rewS : Int}
    (hn : 0 <= nce) (ho1 : 0 <= dynO) (ho2 : 0 <= rewO) :
    branchLoss dynS rewS <= reprLoss nce dynO rewO dynS rewS := by
  unfold reprLoss
  have hb : 0 <= nce + branchLoss dynO rewO := Int.add_nonneg hn (Int.add_nonneg ho1 ho2)
  have h := Int.add_le_add_right hb (branchLoss dynS rewS)
  rw [Int.zero_add] at h
  exact h

theorem reprLoss_zero_aux (nce : Int) : reprLoss nce 0 0 0 0 = nce := by
  unfold reprLoss branchLoss
  rw [Int.add_zero, Int.add_zero, Int.add_zero]

theorem reprLoss_mono {n1 n2 dO1 dO2 rO1 rO2 dS1 dS2 rS1 rS2 : Int}
    (hn : n1 <= n2) (hdo : dO1 <= dO2) (hro : rO1 <= rO2) (hds : dS1 <= dS2) (hrs : rS1 <= rS2) :
    reprLoss n1 dO1 rO1 dS1 rS1 <= reprLoss n2 dO2 rO2 dS2 rS2 := by
  unfold reprLoss branchLoss
  exact Int.add_le_add (Int.add_le_add hn (Int.add_le_add hdo hro)) (Int.add_le_add hds hrs)

end StateGuidedInfonceBound
