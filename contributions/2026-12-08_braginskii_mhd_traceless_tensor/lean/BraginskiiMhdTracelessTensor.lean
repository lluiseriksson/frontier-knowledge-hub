/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11395
  Kempf & Rincon — Braginskii Viscous Tensor & MHD Pressure Identities
  (20 theorems, Init-only).
-/

namespace BraginskiiMhdTracelessTensor

def bbTrace3Scaled (bx byy bz : Int) : Int :=
  (3 * (bx * bx) - (bx * bx + byy * byy + bz * bz))
  + (3 * (byy * byy) - (bx * bx + byy * byy + bz * bz))
  + (3 * (bz * bz) - (bx * bx + byy * byy + bz * bz))

def bNormSq (bx byy bz : Int) : Int := bx * bx + byy * byy + bz * bz

def bragCoeff (muB bbGrad divV : Int) : Int := muB * (3 * bbGrad - divV)

def totalPress (p pB : Int) : Int := p + pB

theorem mhd_sq_nonneg (u : Int) : 0 <= u * u := by
  cases (inferInstance : Decidable (0 <= u)) with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse hn =>
    have hneg := Int.neg_nonneg_of_nonpos (Int.le_of_lt (Int.lt_of_not_ge hn))
    have hm := Int.mul_nonneg hneg hneg
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem bNormSq_nonneg (bx byy bz : Int) : 0 <= bNormSq bx byy bz :=
  Int.add_nonneg (Int.add_nonneg (mhd_sq_nonneg bx) (mhd_sq_nonneg byy)) (mhd_sq_nonneg bz)

theorem bNormSq_even (bx byy bz : Int) : bNormSq (-bx) (-byy) (-bz) = bNormSq bx byy bz := by
  unfold bNormSq
  rw [Int.neg_mul_neg bx bx, Int.neg_mul_neg byy byy, Int.neg_mul_neg bz bz]

theorem bbTrace3Scaled_zero (bx byy bz : Int) : bbTrace3Scaled bx byy bz = 0 := by
  unfold bbTrace3Scaled
  let n := bx * bx + byy * byy + bz * bz
  change (3 * (bx * bx) - n) + (3 * (byy * byy) - n) + (3 * (bz * bz) - n) = 0
  rw [@Int.sub_eq_add_neg (3 * (bx * bx)) n, @Int.sub_eq_add_neg (3 * (byy * byy)) n, @Int.sub_eq_add_neg (3 * (bz * bz)) n]
  have hre : (3 * (bx * bx) + -n) + (3 * (byy * byy) + -n) + (3 * (bz * bz) + -n) =
      (3 * (bx * bx) + 3 * (byy * byy) + 3 * (bz * bz)) + (-n + -n + -n) := by
    rw [Int.add_assoc (3 * (bx * bx)) (-n) (3 * (byy * byy) + -n)]
    rw [Int.add_comm (-n) (3 * (byy * byy) + -n), Int.add_assoc (3 * (byy * byy)) (-n) (-n)]
    rw [<- Int.add_assoc (3 * (bx * bx)) (3 * (byy * byy)) (-n + -n)]
    rw [Int.add_assoc (3 * (bx * bx) + 3 * (byy * byy)) (-n + -n) (3 * (bz * bz) + -n)]
    rw [Int.add_comm (-n + -n) (3 * (bz * bz) + -n), Int.add_assoc (3 * (bz * bz)) (-n) (-n + -n)]
    rw [<- Int.add_assoc (3 * (bx * bx) + 3 * (byy * byy)) (3 * (bz * bz)) (-n + (-n + -n))]
    rw [<- Int.add_assoc (-n) (-n) (-n)]
  rw [hre]
  have hmul : 3 * (bx * bx) + 3 * (byy * byy) + 3 * (bz * bz) = 3 * n := by
    rw [<- Int.mul_add 3 (bx * bx) (byy * byy), <- Int.mul_add 3 (bx * bx + byy * byy) (bz * bz)]
  have hneg3 : -n + -n + -n = -(3 * n) := by
    rw [<- @Int.neg_add n n, <- @Int.neg_add (n + n) n]
    have h2 : n + n = 2 * n := (Int.two_mul n).symm
    have h3 : 2 * n + n = 3 * n := by
      have hd : (2 + 1) * n = 2 * n + 1 * n := Int.add_mul 2 1 n
      rw [Int.one_mul] at hd
      exact hd.symm
    rw [h2, h3]
  rw [hmul, hneg3, Int.add_right_neg]

theorem bragCoeff_zero_mu (bbGrad divV : Int) : bragCoeff 0 bbGrad divV = 0 :=
  Int.zero_mul _

theorem bragCoeff_incompressible (muB bbGrad : Int) :
    bragCoeff muB bbGrad 0 = 3 * muB * bbGrad := by
  unfold bragCoeff
  rw [Int.sub_zero, <- Int.mul_assoc muB 3 bbGrad, Int.mul_comm muB 3]

theorem bragCoeff_isotropic (muB k : Int) : bragCoeff muB k (3 * k) = 0 := by
  unfold bragCoeff
  rw [Int.sub_self, Int.mul_zero]

theorem bragCoeff_mono_bbGrad {muB g1 g2 divV : Int} (hm : 0 <= muB) (hg : g1 <= g2) :
    bragCoeff muB g1 divV <= bragCoeff muB g2 divV :=
  Int.mul_le_mul_of_nonneg_left
    (Int.sub_le_sub_right (Int.mul_le_mul_of_nonneg_left hg (Int.le_of_lt (by decide : (0 : Int) < 3))) divV)
    hm

theorem bragCoeff_anti_divV {muB bbGrad d1 d2 : Int} (hm : 0 <= muB) (hd : d1 <= d2) :
    bragCoeff muB bbGrad d2 <= bragCoeff muB bbGrad d1 :=
  Int.mul_le_mul_of_nonneg_left (Int.sub_le_sub_left hd (3 * bbGrad)) hm

theorem totalPress_comm (p pB : Int) : totalPress p pB = totalPress pB p := Int.add_comm p pB

theorem totalPress_nonneg {p pB : Int} (hp : 0 <= p) (hb : 0 <= pB) : 0 <= totalPress p pB :=
  Int.add_nonneg hp hb

theorem totalPress_ge_p {p pB : Int} (hb : 0 <= pB) : p <= totalPress p pB := by
  have h := Int.add_le_add_left hb p
  rw [Int.add_zero] at h
  exact h

theorem totalPress_ge_pB {p pB : Int} (hp : 0 <= p) : pB <= totalPress p pB := by
  rw [totalPress_comm]
  exact totalPress_ge_p hp

theorem totalPress_mono_p {p1 p2 pB : Int} (h : p1 <= p2) :
    totalPress p1 pB <= totalPress p2 pB := Int.add_le_add_right h pB

theorem totalPress_mono_pB {p b1 b2 : Int} (h : b1 <= b2) :
    totalPress p b1 <= totalPress p b2 := Int.add_le_add_left h p

theorem bNormSq_unit_z : bNormSq 0 0 1 = 1 := rfl

theorem bNormSq_pythag34 : bNormSq 3 4 0 = 25 := rfl

theorem bbTrace3Scaled_sample : bbTrace3Scaled 3 4 5 = 0 := rfl

theorem bragCoeff_sample : bragCoeff 2 4 5 = 14 := rfl

theorem totalPress_sample : totalPress 8 3 = 11 := rfl

end BraginskiiMhdTracelessTensor
