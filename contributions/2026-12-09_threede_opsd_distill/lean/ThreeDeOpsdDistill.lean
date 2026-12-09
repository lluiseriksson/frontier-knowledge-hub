/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.10959
  Chen et al. — 3DE-Agent OPSD On-Policy Distillation Loss & Quadratic Triangle Bound
  (20 theorems, Init-only).
-/

namespace ThreeDeOpsdDistill

def opsdLoss (fs ft invVar : Int) : Int := invVar * ((fs - ft) * (fs - ft))

def hybridStep (t tMax zOn zOff : Int) : Int :=
  if _h : tMax < 2 * t then zOn else zOff

theorem op_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem opsdLoss_nonneg {fs ft invVar : Int} (hw : 0 <= invVar) :
    0 <= opsdLoss fs ft invVar :=
  Int.mul_nonneg hw (op_sq_nonneg (fs - ft))

theorem opsdLoss_zero_match (f invVar : Int) : opsdLoss f f invVar = 0 := by
  unfold opsdLoss
  rw [Int.sub_self, Int.mul_zero, Int.mul_zero]

theorem opsdLoss_zero_weight (fs ft : Int) : opsdLoss fs ft 0 = 0 := by
  unfold opsdLoss
  exact Int.zero_mul _

theorem opsdLoss_symm (fs ft invVar : Int) : opsdLoss ft fs invVar = opsdLoss fs ft invVar := by
  unfold opsdLoss
  have hs : (ft - fs) * (ft - fs) = (fs - ft) * (fs - ft) := by
    have hn : ft - fs = -(fs - ft) := by
      rw [@Int.sub_eq_add_neg fs ft, @Int.neg_add fs (-ft), Int.neg_neg, Int.add_comm (-fs) ft]
      rw [<- @Int.sub_eq_add_neg ft fs]
    rw [hn, Int.neg_mul_neg]
  rw [hs]

theorem opsdLoss_shift (fs ft c invVar : Int) :
    opsdLoss (fs + c) (ft + c) invVar = opsdLoss fs ft invVar := by
  unfold opsdLoss
  have hd : (fs + c) - (ft + c) = fs - ft := by
    rw [@Int.sub_eq_add_neg (fs + c) (ft + c), @Int.neg_add ft c]
    rw [Int.add_assoc fs c (-ft + -c), Int.add_comm c (-ft + -c)]
    rw [Int.add_assoc (-ft) (-c) c, Int.add_left_neg, Int.add_zero]
    rw [<- @Int.sub_eq_add_neg fs ft]
  rw [hd]

theorem opsdLoss_scale_f (k fs ft invVar : Int) :
    opsdLoss (k * fs) (k * ft) invVar = k * k * opsdLoss fs ft invVar := by
  unfold opsdLoss
  rw [<- Int.mul_sub k fs ft]
  have hsq : (k * (fs - ft)) * (k * (fs - ft)) = k * k * ((fs - ft) * (fs - ft)) := by
    rw [Int.mul_assoc k (fs - ft) _, Int.mul_comm (fs - ft) (k * _), Int.mul_assoc k _ _, <- Int.mul_assoc k k _]
  rw [hsq, <- Int.mul_assoc invVar (k * k) _, Int.mul_comm invVar (k * k), Int.mul_assoc (k * k) invVar _]

theorem opsdLoss_scale_w (k fs ft invVar : Int) :
    opsdLoss fs ft (k * invVar) = k * opsdLoss fs ft invVar := by
  unfold opsdLoss
  exact Int.mul_assoc k invVar ((fs - ft) * (fs - ft))

theorem opsdLoss_mono_w {fs ft w1 w2 : Int} (hw : w1 <= w2) :
    opsdLoss fs ft w1 <= opsdLoss fs ft w2 := by
  unfold opsdLoss
  exact Int.mul_le_mul_of_nonneg_right hw (op_sq_nonneg (fs - ft))

theorem opsd_quad_sum_bound (a b : Int) : (a + b) * (a + b) <= 2 * (a * a + b * b) := by
  apply Int.le_of_sub_nonneg
  have hsq : 0 <= (a - b) * (a - b) := op_sq_nonneg (a - b)
  have hex : 2 * (a * a + b * b) - (a + b) * (a + b) = (a - b) * (a - b) := by
    have ha : (a + b) * (a + b) = a * a + b * b + 2 * (a * b) := by
      rw [Int.add_mul a b (a + b), Int.mul_add a a b, Int.mul_add b a b, Int.mul_comm b a]
      rw [Int.add_assoc (a * a) (a * b) (a * b + b * b), <- Int.add_assoc (a * b) (a * b) (b * b)]
      rw [Int.add_comm (a * b + a * b) (b * b), <- Int.add_assoc (a * a) (b * b) (a * b + a * b)]
      rw [<- Int.two_mul (a * b)]
    have hs : (a - b) * (a - b) = (a * a + b * b) - 2 * (a * b) := by
      rw [Int.sub_mul a b (a - b), Int.mul_sub a a b, Int.mul_sub b a b, Int.mul_comm b a]
      rw [@Int.sub_eq_add_neg (a * a) (a * b), @Int.sub_eq_add_neg (a * b) (b * b)]
      rw [@Int.sub_eq_add_neg (a * a + -(a * b)) (a * b + -(b * b)), @Int.neg_add (a * b) (-(b * b)), Int.neg_neg]
      rw [Int.add_assoc (a * a) (-(a * b)) (-(a * b) + b * b), <- Int.add_assoc (-(a * b)) (-(a * b)) (b * b)]
      rw [Int.add_comm (-(a * b) + -(a * b)) (b * b), <- Int.add_assoc (a * a) (b * b) (-(a * b) + -(a * b))]
      rw [<- @Int.neg_add (a * b) (a * b), <- Int.two_mul (a * b), <- @Int.sub_eq_add_neg (a * a + b * b) (2 * (a * b))]
    rw [ha, hs, Int.mul_add 2 (a * a) (b * b), Int.two_mul (a * a), Int.two_mul (b * b)]
    rw [@Int.sub_eq_add_neg ((a * a + a * a) + (b * b + b * b)) ((a * a + b * b) + 2 * (a * b))]
    rw [@Int.neg_add (a * a + b * b) (2 * (a * b)), @Int.neg_add (a * a) (b * b)]
    rw [<- Int.add_assoc ((a * a + a * a) + (b * b + b * b)) (-(a * a) + -(b * b)) (-(2 * (a * b)))]
    have hcore : ((a * a + a * a) + (b * b + b * b)) + (-(a * a) + -(b * b)) = a * a + b * b := by
      rw [Int.add_assoc (a * a + a * a) (b * b + b * b) (-(a * a) + -(b * b))]
      rw [Int.add_comm (b * b + b * b) (-(a * a) + -(b * b)), Int.add_assoc (-(a * a)) (-(b * b)) (b * b + b * b)]
      rw [Int.add_comm (-(b * b)) (b * b + b * b), Int.add_assoc (b * b) (b * b) (-(b * b)), Int.add_right_neg, Int.add_zero]
      rw [Int.add_assoc (a * a) (a * a) (-(a * a) + b * b), <- Int.add_assoc (a * a) (-(a * a)) (b * b), Int.add_right_neg, Int.zero_add]
    rw [hcore, <- @Int.sub_eq_add_neg (a * a + b * b) (2 * (a * b))]
  rw [hex]
  exact hsq

theorem opsd_triangle_sq (fs ft fg : Int) :
    (fs - fg) * (fs - fg) <= 2 * ((fs - ft) * (fs - ft) + (ft - fg) * (ft - fg)) := by
  have hs : fs - fg = (fs - ft) + (ft - fg) := by
    rw [@Int.sub_eq_add_neg fs ft, @Int.sub_eq_add_neg ft fg, @Int.sub_eq_add_neg fs fg]
    rw [Int.add_assoc fs (-ft) (ft + -fg), <- Int.add_assoc (-ft) ft (-fg), Int.add_left_neg, Int.zero_add]
  rw [hs]
  exact opsd_quad_sum_bound (fs - ft) (ft - fg)

theorem opsdLoss_triangle {fs ft fg invVar : Int} (hw : 0 <= invVar) :
    opsdLoss fs fg invVar <= 2 * (opsdLoss fs ft invVar + opsdLoss ft fg invVar) := by
  unfold opsdLoss
  rw [<- Int.mul_add invVar ((fs - ft) * (fs - ft)) ((ft - fg) * (ft - fg))]
  rw [<- Int.mul_assoc 2 invVar _, Int.mul_comm 2 invVar, Int.mul_assoc invVar 2 _]
  exact Int.mul_le_mul_of_nonneg_left (opsd_triangle_sq fs ft fg) hw

theorem hybridStep_on_policy {t tMax zOn zOff : Int} (h : tMax < 2 * t) :
    hybridStep t tMax zOn zOff = zOn := by
  unfold hybridStep
  exact dite_eq_left h

theorem hybridStep_off_policy {t tMax zOn zOff : Int} (h : 2 * t <= tMax) :
    hybridStep t tMax zOn zOff = zOff := by
  unfold hybridStep
  match (inferInstance : Decidable (tMax < 2 * t)) with
  | isTrue hlt => exact False.elim (Int.lt_irrefl tMax (Int.lt_of_lt_of_le hlt h))
  | isFalse hnlt => exact dite_eq_right hnlt

theorem hybridStep_full (t zOn zOff : Int) (ht : 0 < t) :
    hybridStep t t zOn zOff = zOn := by
  apply hybridStep_on_policy
  have ha := Int.add_lt_add_of_le_of_lt (Int.le_refl t) ht
  rw [Int.add_zero, <- Int.two_mul t] at ha
  exact ha

theorem hybridStep_start (tMax zOn zOff : Int) (ht : 2 <= tMax) :
    hybridStep 1 tMax zOn zOff = zOff :=
  hybridStep_off_policy ht

theorem hybridStep_equal_branch (t tMax z : Int) : hybridStep t tMax z z = z := by
  unfold hybridStep
  match (inferInstance : Decidable (tMax < 2 * t)) with
  | isTrue h => rw [dite_eq_left h]
  | isFalse h => rw [dite_eq_right h]

theorem opsdLoss_zero_ft (fs invVar : Int) : opsdLoss fs 0 invVar = invVar * (fs * fs) := by
  unfold opsdLoss
  rw [Int.sub_zero]

theorem opsdLoss_neg_fs_ft (fs ft invVar : Int) :
    opsdLoss (-fs) (-ft) invVar = opsdLoss fs ft invVar := by
  have h := opsdLoss_scale_f (-1) fs ft invVar
  have hm : forall x : Int, (-1 : Int) * x = -x := by
    intro x
    rw [Int.neg_mul 1 x, Int.one_mul]
  rw [hm fs, hm ft] at h
  have hc : (-1 : Int) * (-1) = 1 := rfl
  rw [hc, Int.one_mul] at h
  exact h

theorem opsdLoss_pos_strict {fs ft invVar : Int} (hw : 0 < invVar) (hlt : ft < fs) :
    0 < opsdLoss fs ft invVar :=
  Int.mul_pos hw (Int.mul_pos (Int.sub_pos.mpr hlt) (Int.sub_pos.mpr hlt))

end ThreeDeOpsdDistill
