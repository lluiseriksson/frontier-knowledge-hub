/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11142
  Xiao-Tian Xu — Stellar Ionized Mean Molecular Weight 1/mu Identity & Roche Mass-Transfer Exponent
  (20 theorems, Init-only).
-/

namespace BhWdMeanMolecularWeight

def invMuRaw (x y z : Int) : Int := 8 * x + 3 * y + 2 * z

def invMuElim (s y z : Int) : Int := 8 * s - 5 * y - 6 * z

def rocheRate (zStar zLobe : Int) : Int := zStar - zLobe

theorem invMuRaw_eq_elim (s y z : Int) :
    invMuRaw (s - y - z) y z = invMuElim s y z := by
  unfold invMuRaw invMuElim
  rw [Int.mul_sub 8 (s - y) z, Int.mul_sub 8 s y]
  have h85 : 8 * y - 3 * y = 5 * y := by
    have ht : (8 : Int) - 3 = 5 := rfl
    rw [<- Int.sub_mul 8 3 y, ht]
  have h86 : 8 * z - 2 * z = 6 * z := by
    have ht : (8 : Int) - 2 = 6 := rfl
    rw [<- Int.sub_mul 8 2 z, ht]
  rw [@Int.sub_eq_add_neg (8 * s - 8 * y) (8 * z), Int.add_assoc (8 * s - 8 * y) (-(8 * z)) (3 * y)]
  rw [Int.add_comm (-(8 * z)) (3 * y), <- Int.add_assoc (8 * s - 8 * y) (3 * y) (-(8 * z))]
  rw [@Int.sub_eq_add_neg (8 * s) (8 * y), Int.add_assoc (8 * s) (-(8 * y)) (3 * y)]
  rw [Int.add_comm (-(8 * y)) (3 * y), <- @Int.sub_eq_add_neg (3 * y) (8 * y), <- Int.neg_sub (8 * y) (3 * y)]
  rw [h85, <- @Int.sub_eq_add_neg (8 * s) (5 * y)]
  rw [Int.add_assoc (8 * s - 5 * y) (-(8 * z)) (2 * z)]
  rw [Int.add_comm (-(8 * z)) (2 * z), <- @Int.sub_eq_add_neg (2 * z) (8 * z), <- Int.neg_sub (8 * z) (2 * z)]
  rw [h86, <- @Int.sub_eq_add_neg (8 * s - 5 * y) (6 * z)]

theorem invMuRaw_pure_H (s : Int) : invMuRaw s 0 0 = 8 * s := by
  unfold invMuRaw
  rw [Int.mul_zero 3, Int.mul_zero 2, Int.add_zero, Int.add_zero]

theorem invMuRaw_pure_He (s : Int) : invMuRaw 0 s 0 = 3 * s := by
  unfold invMuRaw
  rw [Int.mul_zero 8, Int.zero_add, Int.mul_zero 2, Int.add_zero]

theorem invMuRaw_pure_Z (s : Int) : invMuRaw 0 0 s = 2 * s := by
  unfold invMuRaw
  rw [Int.mul_zero 8, Int.mul_zero 3, Int.add_zero, Int.zero_add]

theorem invMuRaw_nonneg {x y z : Int} (hx : 0 <= x) (hy : 0 <= y) (hz : 0 <= z) :
    0 <= invMuRaw x y z :=
  Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (by decide : (0 : Int) <= 8) hx)
    (Int.mul_nonneg (by decide : (0 : Int) <= 3) hy))
    (Int.mul_nonneg (by decide : (0 : Int) <= 2) hz)

theorem invMuRaw_bounds {x y z : Int} (hx : 0 <= x) (hy : 0 <= y) (_hz : 0 <= z) :
    2 * (x + y + z) <= invMuRaw x y z := by
  unfold invMuRaw
  rw [Int.mul_add 2 (x + y) z, Int.mul_add 2 x y]
  have hx2 : 2 * x <= 8 * x := Int.mul_le_mul_of_nonneg_right (by decide : (2 : Int) <= 8) hx
  have hy2 : 2 * y <= 3 * y := Int.mul_le_mul_of_nonneg_right (by decide : (2 : Int) <= 3) hy
  exact Int.add_le_add_right (Int.add_le_add hx2 hy2) (2 * z)

theorem invMuRaw_upper {x y z : Int} (_hx : 0 <= x) (hy : 0 <= y) (hz : 0 <= z) :
    invMuRaw x y z <= 8 * (x + y + z) := by
  unfold invMuRaw
  rw [Int.mul_add 8 (x + y) z, Int.mul_add 8 x y]
  have hy8 : 3 * y <= 8 * y := Int.mul_le_mul_of_nonneg_right (by decide : (3 : Int) <= 8) hy
  have hz8 : 2 * z <= 8 * z := Int.mul_le_mul_of_nonneg_right (by decide : (2 : Int) <= 8) hz
  exact Int.add_le_add (Int.add_le_add_left hy8 (8 * x)) hz8

theorem invMuElim_mono_s {s1 s2 y z : Int} (hs : s1 <= s2) : invMuElim s1 y z <= invMuElim s2 y z := by
  unfold invMuElim
  exact Int.sub_le_sub_right (Int.sub_le_sub_right (Int.mul_le_mul_of_nonneg_left hs (by decide : (0 : Int) <= 8)) (5 * y)) (6 * z)

theorem invMuElim_anti_y {s y1 y2 z : Int} (hy : y1 <= y2) : invMuElim s y2 z <= invMuElim s y1 z := by
  unfold invMuElim
  exact Int.sub_le_sub_right (Int.sub_le_sub_left (Int.mul_le_mul_of_nonneg_left hy (by decide : (0 : Int) <= 5)) (8 * s)) (6 * z)

theorem invMuElim_anti_z {s y z1 z2 : Int} (hz : z1 <= z2) : invMuElim s y z2 <= invMuElim s y z1 := by
  unfold invMuElim
  exact Int.sub_le_sub_left (Int.mul_le_mul_of_nonneg_left hz (by decide : (0 : Int) <= 6)) (8 * s - 5 * y)

theorem invMuRaw_scale (k x y z : Int) : invMuRaw (k * x) (k * y) (k * z) = k * invMuRaw x y z := by
  unfold invMuRaw
  rw [<- Int.mul_assoc 8 k x, Int.mul_comm 8 k, Int.mul_assoc k 8 x]
  rw [<- Int.mul_assoc 3 k y, Int.mul_comm 3 k, Int.mul_assoc k 3 y]
  rw [<- Int.mul_assoc 2 k z, Int.mul_comm 2 k, Int.mul_assoc k 2 z]
  rw [<- Int.mul_add k (8 * x) (3 * y), <- Int.mul_add k (8 * x + 3 * y) (2 * z)]

theorem rocheRate_critical (z : Int) : rocheRate z z = 0 := by
  unfold rocheRate
  exact Int.sub_self z

theorem rocheRate_expanding {zStar zLobe : Int} (h : zLobe <= zStar) : 0 <= rocheRate zStar zLobe :=
  Int.sub_nonneg_of_le h

theorem rocheRate_shrinking {zStar zLobe : Int} (h : zStar <= zLobe) : rocheRate zStar zLobe <= 0 :=
  Int.sub_nonpos_of_le h

theorem rocheRate_shift (zStar zLobe c : Int) : rocheRate (zStar + c) (zLobe + c) = rocheRate zStar zLobe := by
  unfold rocheRate
  exact Int.add_sub_add_right zStar c zLobe

theorem rocheRate_add_decomp (zPhi zY zLobe : Int) :
    rocheRate (zPhi + zY) zLobe = rocheRate zPhi zLobe + zY := by
  unfold rocheRate
  rw [@Int.sub_eq_add_neg (zPhi + zY) zLobe, Int.add_assoc zPhi zY (-zLobe), Int.add_comm zY (-zLobe)]
  rw [<- Int.add_assoc zPhi (-zLobe) zY, <- @Int.sub_eq_add_neg zPhi zLobe]

theorem invMuRaw_sample : invMuRaw 70 28 2 = 648 := rfl

theorem invMuElim_sample : invMuElim 100 28 2 = 648 := rfl

theorem rocheRate_sample : rocheRate 5 2 = 3 := rfl

theorem invMuRaw_he_sample : invMuRaw 0 100 0 = 300 := rfl

end BhWdMeanMolecularWeight
