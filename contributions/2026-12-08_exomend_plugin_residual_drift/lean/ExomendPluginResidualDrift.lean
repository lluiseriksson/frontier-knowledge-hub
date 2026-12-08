/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11406
  Ma et al. — ExoMend Plug-in Residual Correction & Gradient Bounds
  (20 theorems, Init-only).
-/

namespace ExomendPluginResidualDrift

def exoPred (f c u : Int) : Int := f + c + u

def exoGradNum (p d bbar pi : Int) : Int := p * d + bbar * pi

def exoMass (mMinus mPlus : Int) : Int := mMinus + mPlus

theorem exoPred_zero_corr (f : Int) : exoPred f 0 0 = f := by
  unfold exoPred
  rw [Int.add_zero, Int.add_zero]

theorem exoPred_zero_c (f u : Int) : exoPred f 0 u = f + u := by
  unfold exoPred
  rw [Int.add_zero]

theorem exoPred_zero_u (f c : Int) : exoPred f c 0 = f + c := Int.add_zero (f + c)

theorem exoPred_reassoc (f c u : Int) : exoPred f c u = f + (c + u) :=
  Int.add_assoc f c u

theorem exoPred_comm_cu (f c u : Int) : exoPred f c u = exoPred f u c := by
  unfold exoPred
  rw [Int.add_assoc f c u, Int.add_comm c u, <- Int.add_assoc f u c]

theorem exoPred_mono_f {f1 f2 c u : Int} (h : f1 <= f2) :
    exoPred f1 c u <= exoPred f2 c u :=
  Int.add_le_add_right (Int.add_le_add_right h c) u

theorem exoPred_mono_c {f c1 c2 u : Int} (h : c1 <= c2) :
    exoPred f c1 u <= exoPred f c2 u :=
  Int.add_le_add_right (Int.add_le_add_left h f) u

theorem exoPred_mono_u {f c u1 u2 : Int} (h : u1 <= u2) :
    exoPred f c u1 <= exoPred f c u2 :=
  Int.add_le_add_left h (f + c)

theorem exoGradNum_nonneg {p d bbar pi : Int}
    (hp : 0 <= p) (hd : 0 <= d) (hb : 0 <= bbar) (hpi : 0 <= pi) :
    0 <= exoGradNum p d bbar pi :=
  Int.add_nonneg (Int.mul_nonneg hp hd) (Int.mul_nonneg hb hpi)

theorem exoGradNum_zero_bbar (p d pi : Int) : exoGradNum p d 0 pi = p * d := by
  unfold exoGradNum
  rw [Int.zero_mul, Int.add_zero]

theorem exoGradNum_zero_pi (p d bbar : Int) : exoGradNum p d bbar 0 = p * d := by
  unfold exoGradNum
  rw [Int.mul_zero, Int.add_zero]

theorem exoGradNum_mono_p {p1 p2 d bbar pi : Int} (hp : p1 <= p2) (hd : 0 <= d) :
    exoGradNum p1 d bbar pi <= exoGradNum p2 d bbar pi :=
  Int.add_le_add_right (Int.mul_le_mul_of_nonneg_right hp hd) (bbar * pi)

theorem exoGradNum_mono_pi {p d bbar pi1 pi2 : Int} (hpi : pi1 <= pi2) (hb : 0 <= bbar) :
    exoGradNum p d bbar pi1 <= exoGradNum p d bbar pi2 :=
  Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left hpi hb) (p * d)

theorem exoGradNum_mono_bbar {p d b1 b2 pi : Int} (hb : b1 <= b2) (hpi : 0 <= pi) :
    exoGradNum p d b1 pi <= exoGradNum p d b2 pi :=
  Int.add_le_add_left (Int.mul_le_mul_of_nonneg_right hb hpi) (p * d)

theorem exoMass_comm (a b : Int) : exoMass a b = exoMass b a := Int.add_comm a b

theorem exoMass_nonneg {a b : Int} (ha : 0 <= a) (hb : 0 <= b) : 0 <= exoMass a b :=
  Int.add_nonneg ha hb

theorem exoMass_ge_left {a b : Int} (hb : 0 <= b) : a <= exoMass a b := by
  have h := Int.add_le_add_left hb a
  rw [Int.add_zero] at h
  exact h

theorem exoPred_sample : exoPred 10 2 3 = 15 := rfl

theorem exoGradNum_sample : exoGradNum 3 4 2 5 = 22 := rfl

theorem exoMass_sample : exoMass 6 7 = 13 := rfl

end ExomendPluginResidualDrift
