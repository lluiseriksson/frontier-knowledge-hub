/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11591
  Llenas Segura & Casas — TriBIT: Triangle Counting Using Binary Tensor Cores
  (20 theorems, Init-only).
-/

namespace TribitBinaryTriangleCounting

def triInd (aij ajk aik : Nat) : Nat := aij * ajk * aik

def sixFold (tc : Nat) : Nat := 6 * tc

def knTriangles (n : Nat) : Nat := (n * (n - 1) * (n - 2)) / 6

def dot32UpperStart (i : Nat) : Nat := i / 32

theorem triInd_comm_ij_jk (aij ajk aik : Nat) :
    triInd aij ajk aik = triInd ajk aij aik := by
  unfold triInd
  rw [Nat.mul_comm aij ajk]

theorem triInd_comm_jk_ik (aij ajk aik : Nat) :
    triInd aij ajk aik = triInd aij aik ajk := by
  unfold triInd
  rw [Nat.mul_assoc aij ajk aik, Nat.mul_comm ajk aik, <- Nat.mul_assoc]

theorem triInd_zero_first (ajk aik : Nat) : triInd 0 ajk aik = 0 := by
  unfold triInd
  rw [Nat.zero_mul, Nat.zero_mul]

theorem triInd_zero_second (aij aik : Nat) : triInd aij 0 aik = 0 := by
  unfold triInd
  rw [Nat.mul_zero, Nat.zero_mul]

theorem triInd_zero_third (aij ajk : Nat) : triInd aij ajk 0 = 0 :=
  Nat.mul_zero (aij * ajk)

theorem triInd_all_one : triInd 1 1 1 = 1 := rfl

theorem triInd_bit_le_one {a b c : Nat} (ha : a <= 1) (hb : b <= 1) (hc : c <= 1) :
    triInd a b c <= 1 := by
  unfold triInd
  exact Nat.le_trans (Nat.mul_le_mul (Nat.mul_le_mul ha hb) hc) (by decide)

theorem sixFold_zero : sixFold 0 = 0 := rfl

theorem sixFold_div_six (tc : Nat) : sixFold tc / 6 = tc := by
  unfold sixFold
  rw [Nat.mul_comm 6 tc]
  exact Nat.mul_div_cancel tc (by decide : 0 < 6)

theorem sixFold_add (t1 t2 : Nat) : sixFold (t1 + t2) = sixFold t1 + sixFold t2 :=
  Nat.mul_add 6 t1 t2

theorem sixFold_monotone {t1 t2 : Nat} (h : t1 <= t2) : sixFold t1 <= sixFold t2 :=
  Nat.mul_le_mul_left 6 h

theorem knTriangles_zero : knTriangles 0 = 0 := rfl

theorem knTriangles_one : knTriangles 1 = 0 := rfl

theorem knTriangles_two : knTriangles 2 = 0 := rfl

theorem knTriangles_three : knTriangles 3 = 1 := rfl

theorem knTriangles_four : knTriangles 4 = 4 := rfl

theorem knTriangles_five : knTriangles 5 = 10 := rfl

theorem dot32UpperStart_le_block (i : Nat) : 32 * dot32UpperStart i <= i := by
  unfold dot32UpperStart
  exact Nat.mul_div_le i 32

theorem dot32UpperStart_monotone {i1 i2 : Nat} (h : i1 <= i2) :
    dot32UpperStart i1 <= dot32UpperStart i2 :=
  Nat.div_le_div_right h

theorem knTriangles_six : knTriangles 6 = 20 := rfl

end TribitBinaryTriangleCounting
