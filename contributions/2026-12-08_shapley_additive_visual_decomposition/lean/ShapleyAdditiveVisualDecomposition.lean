/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11495
  Weng, Zheng & Lee — Shapley Additive Contribution Decomposition in 3DQA
  (20 theorems, Init-only).
-/

namespace ShapleyAdditiveVisualDecomposition

def zTotal (zLang zUp zUi zS : Int) : Int := zLang + zUp + zUi + zS

def margVal (vBase cJ : Int) : Int := (vBase + cJ) - vBase

def shapleyAvg4 (w0 w1 w2 w3 m0 m1 m2 m3 : Int) : Int :=
  w0 * m0 + w1 * m1 + w2 * m2 + w3 * m3

theorem margVal_const (vBase cJ : Int) : margVal vBase cJ = cJ := by
  unfold margVal
  rw [Int.add_comm vBase cJ, Int.add_sub_cancel]

theorem margVal_zero (vBase : Int) : margVal vBase 0 = 0 :=
  margVal_const vBase 0

theorem margVal_nonneg {vBase cJ : Int} (h : 0 <= cJ) : 0 <= margVal vBase cJ := by
  rw [margVal_const]
  exact h

theorem margVal_mono {v1 v2 c1 c2 : Int} (h : c1 <= c2) :
    margVal v1 c1 <= margVal v2 c2 := by
  rw [margVal_const, margVal_const]
  exact h

theorem shapleyAvg4_const (w0 w1 w2 w3 c sumW : Int) (hw : w0 + w1 + w2 + w3 = sumW) :
    shapleyAvg4 w0 w1 w2 w3 c c c c = sumW * c := by
  unfold shapleyAvg4
  rw [<- Int.add_mul w0 w1 c, <- Int.add_mul (w0 + w1) w2 c, <- Int.add_mul (w0 + w1 + w2) w3 c, hw]

theorem shapleyAvg4_unit_const (w0 w1 w2 w3 c : Int) (hw : w0 + w1 + w2 + w3 = 1) :
    shapleyAvg4 w0 w1 w2 w3 c c c c = c := by
  rw [shapleyAvg4_const w0 w1 w2 w3 c 1 hw, Int.one_mul]

theorem shapleyAvg4_symm_weights (a b c d : Int) :
    a + b + c + d = d + c + b + a := by
  rw [Int.add_assoc (a + b) c d, Int.add_comm (a + b) (c + d), Int.add_comm c d, Int.add_comm a b]
  rw [<- Int.add_assoc (d + c) b a]

theorem shapleyAvg4_nonneg {w0 w1 w2 w3 m0 m1 m2 m3 : Int}
    (hw0 : 0 <= w0) (hw1 : 0 <= w1) (hw2 : 0 <= w2) (hw3 : 0 <= w3)
    (hm0 : 0 <= m0) (hm1 : 0 <= m1) (hm2 : 0 <= m2) (hm3 : 0 <= m3) :
    0 <= shapleyAvg4 w0 w1 w2 w3 m0 m1 m2 m3 :=
  Int.add_nonneg
    (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg hw0 hm0) (Int.mul_nonneg hw1 hm1)) (Int.mul_nonneg hw2 hm2))
    (Int.mul_nonneg hw3 hm3)

theorem zTotal_zero_visual (zLang : Int) : zTotal zLang 0 0 0 = zLang := by
  unfold zTotal
  rw [Int.add_zero, Int.add_zero, Int.add_zero]

theorem zTotal_zero_lang (zUp zUi zS : Int) : zTotal 0 zUp zUi zS = zUp + zUi + zS := by
  unfold zTotal
  rw [Int.zero_add]

theorem zTotal_nonneg {zL zP zI zS : Int} (h1 : 0 <= zL) (h2 : 0 <= zP) (h3 : 0 <= zI) (h4 : 0 <= zS) :
    0 <= zTotal zL zP zI zS :=
  Int.add_nonneg (Int.add_nonneg (Int.add_nonneg h1 h2) h3) h4

theorem zTotal_mono_lang {a b zP zI zS : Int} (h : a <= b) :
    zTotal a zP zI zS <= zTotal b zP zI zS :=
  Int.add_le_add_right (Int.add_le_add_right (Int.add_le_add_right h zP) zI) zS

theorem zTotal_mono_S {zL zP zI a b : Int} (h : a <= b) :
    zTotal zL zP zI a <= zTotal zL zP zI b :=
  Int.add_le_add_left h (zL + zP + zI)

theorem zTotal_visual_gain (zL zP zI zS : Int) :
    zTotal zL zP zI zS - zL = zP + zI + zS := by
  unfold zTotal
  rw [Int.add_assoc zL zP zI, Int.add_assoc zL (zP + zI) zS]
  rw [Int.add_comm zL (zP + zI + zS), Int.add_sub_cancel]

theorem n4_shapley_weights_sum : (2 : Int) + 1 + 1 + 2 = 6 := rfl

theorem n4_comb_weights_sum : (6 : Int) + 2 + 2 + 2 + 2 + 2 + 2 + 6 = 24 := rfl

theorem n3_comb_weights_sum : (2 : Int) + 1 + 1 + 2 = 6 := rfl

theorem margVal_sample : margVal 17 5 = 5 := rfl

theorem zTotal_sample : zTotal 3 4 2 1 = 10 := rfl

theorem shapleyAvg4_sample : shapleyAvg4 2 1 1 2 5 5 5 5 = 30 := rfl

end ShapleyAdditiveVisualDecomposition
