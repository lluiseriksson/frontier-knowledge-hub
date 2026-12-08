/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11675
  Omer Haq — HIVE: Graph-Valued Probabilistic Latent Memory Total Covariance
  (20 theorems, Init-only).
-/

namespace HiveLatentGraphTotalCovariance

def totalVarSum (expCondVar varCondMean : Int) : Int := expCondVar + varCondMean

def covFromMoments (eXY eX eY : Int) : Int := eXY - eX * eY

def twoPointVarNum (x1 x2 : Int) : Int := (x1 - x2) * (x1 - x2)

theorem hive_sq_nonneg (u : Int) : 0 <= u * u := by
  cases (inferInstance : Decidable (0 <= u)) with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse hn =>
    have hneg : 0 <= -u := Int.neg_nonneg_of_nonpos (Int.le_of_lt (Int.lt_of_not_ge hn))
    have hm : 0 <= (-u) * (-u) := Int.mul_nonneg hneg hneg
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem totalVarSum_ge_cond {ev vm : Int} (hm : 0 <= vm) :
    ev <= totalVarSum ev vm := by
  unfold totalVarSum
  have h := Int.add_le_add_left hm ev
  rw [Int.add_zero] at h
  exact h

theorem totalVarSum_ge_between {ev vm : Int} (he : 0 <= ev) :
    vm <= totalVarSum ev vm := by
  unfold totalVarSum
  have h := Int.add_le_add_right he vm
  rw [Int.zero_add] at h
  exact h

theorem totalVarSum_nonneg {ev vm : Int} (he : 0 <= ev) (hm : 0 <= vm) :
    0 <= totalVarSum ev vm :=
  Int.add_nonneg he hm

theorem totalVarSum_comm (ev vm : Int) :
    totalVarSum ev vm = totalVarSum vm ev := Int.add_comm ev vm

theorem totalVarSum_determ_graph (ev : Int) : totalVarSum ev 0 = ev := Int.add_zero ev

theorem totalVarSum_determ_within (vm : Int) : totalVarSum 0 vm = vm := Int.zero_add vm

theorem covFromMoments_zero_x (eXY eY : Int) : covFromMoments eXY 0 eY = eXY := by
  unfold covFromMoments
  rw [Int.zero_mul, Int.sub_zero]

theorem covFromMoments_zero_y (eXY eX : Int) : covFromMoments eXY eX 0 = eXY := by
  unfold covFromMoments
  rw [Int.mul_zero, Int.sub_zero]

theorem covFromMoments_const (c : Int) : covFromMoments (c * c) c c = 0 :=
  Int.sub_self (c * c)

theorem covFromMoments_symm (eXY eX eY : Int) :
    covFromMoments eXY eX eY = covFromMoments eXY eY eX := by
  unfold covFromMoments
  rw [Int.mul_comm eX eY]

theorem covFromMoments_mono_joint {a1 a2 ex ey : Int} (h : a1 <= a2) :
    covFromMoments a1 ex ey <= covFromMoments a2 ex ey :=
  Int.sub_le_sub_right h (ex * ey)

theorem twoPointVarNum_nonneg (x1 x2 : Int) : 0 <= twoPointVarNum x1 x2 :=
  hive_sq_nonneg _

theorem twoPointVarNum_zero (x : Int) : twoPointVarNum x x = 0 := by
  unfold twoPointVarNum
  rw [Int.sub_self, Int.mul_zero]

theorem twoPointVarNum_symm (x1 x2 : Int) : twoPointVarNum x1 x2 = twoPointVarNum x2 x1 := by
  unfold twoPointVarNum
  rw [<- Int.neg_sub x2 x1, Int.neg_mul_neg]

theorem twoPointVarNum_shift (x1 x2 s : Int) :
    twoPointVarNum (x1 + s) (x2 + s) = twoPointVarNum x1 x2 := by
  unfold twoPointVarNum
  rw [Int.add_sub_add_right x1 s x2]

theorem twoPointVarNum_eq_four_var (x1 x2 : Int) :
    2 * (x1 * x1 + x2 * x2) - (x1 + x2) * (x1 + x2) = twoPointVarNum x1 x2 := by
  unfold twoPointVarNum
  rw [@Int.sub_eq_add_neg x1 x2]
  rw [Int.add_mul x1 (-x2) (x1 + -x2), @Int.mul_add x1 x1 (-x2), @Int.mul_add (-x2) x1 (-x2)]
  rw [Int.neg_mul, Int.mul_neg, Int.mul_neg, Int.neg_mul x2 x2, Int.neg_neg]
  have h21 : x2 * x1 = x1 * x2 := Int.mul_comm x2 x1
  rw [h21, Int.two_mul]
  rw [Int.add_mul x1 x2 (x1 + x2), @Int.mul_add x1 x1 x2, @Int.mul_add x2 x1 x2, h21]
  rw [Int.add_assoc (x1 * x1) (x1 * x2) (x1 * x2 + x2 * x2)]
  rw [<- Int.add_assoc (x1 * x2) (x1 * x2) (x2 * x2), Int.add_comm (x1 * x2 + x1 * x2) (x2 * x2)]
  rw [<- Int.add_assoc (x1 * x1) (x2 * x2) (x1 * x2 + x1 * x2)]
  rw [@Int.sub_eq_add_neg ((x1 * x1 + x2 * x2) + (x1 * x1 + x2 * x2)) ((x1 * x1 + x2 * x2) + (x1 * x2 + x1 * x2))]
  rw [Int.neg_add, Int.add_assoc (x1 * x1 + x2 * x2) (x1 * x1 + x2 * x2) _]
  rw [<- Int.add_assoc (x1 * x1 + x2 * x2) (-(x1 * x1 + x2 * x2)) _, Int.add_right_neg, Int.zero_add]
  rw [@Int.neg_add (x1 * x2) (x1 * x2)]
  rw [Int.add_assoc (x1 * x1) (-(x1 * x2)) (-(x1 * x2) + x2 * x2)]
  rw [<- Int.add_assoc (-(x1 * x2)) (-(x1 * x2)) (x2 * x2), Int.add_comm (-(x1 * x2) + -(x1 * x2)) (x2 * x2)]
  rw [<- Int.add_assoc (x1 * x1) (x2 * x2) (-(x1 * x2) + -(x1 * x2))]

theorem totalVarSum_sample : totalVarSum 6 9 = 15 := rfl

theorem covFromMoments_sample : covFromMoments 12 3 2 = 6 := rfl

theorem twoPointVarNum_sample : twoPointVarNum 7 2 = 25 := rfl

end HiveLatentGraphTotalCovariance
