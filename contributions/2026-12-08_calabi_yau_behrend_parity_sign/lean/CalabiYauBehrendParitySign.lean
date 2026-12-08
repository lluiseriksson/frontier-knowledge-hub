/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11202
  Artan Sheshmani — Calabi-Yau Behrend Pushforward Sign & Hodge Parity Algebra
  (20 theorems, Init-only).
-/

namespace CalabiYauBehrendParitySign

def pushBehrend (s nu : Int) : Int := s * nu

def cyParityFlip (s : Int) : Int := -s

def periodOut (eta5 hdt : Int) : Int := eta5 * hdt

theorem cy_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem pushBehrend_preserves_sq {s : Int} (hs : s * s = 1) (nu : Int) :
    pushBehrend s nu * pushBehrend s nu = nu * nu := by
  unfold pushBehrend
  rw [Int.mul_assoc s nu (s * nu), Int.mul_comm nu (s * nu), Int.mul_assoc s nu nu]
  rw [<- Int.mul_assoc s s (nu * nu), hs, Int.one_mul]

theorem pushBehrend_involutive {s : Int} (hs : s * s = 1) (nu : Int) :
    pushBehrend s (pushBehrend s nu) = nu := by
  unfold pushBehrend
  rw [<- Int.mul_assoc s s nu, hs, Int.one_mul]

theorem pushBehrend_step_neg (s nu : Int) :
    pushBehrend (cyParityFlip s) nu = -(pushBehrend s nu) := by
  unfold pushBehrend cyParityFlip
  exact Int.neg_mul s nu

theorem pushBehrend_two_step (s nu : Int) :
    pushBehrend (cyParityFlip (cyParityFlip s)) nu = pushBehrend s nu := by
  unfold cyParityFlip
  rw [Int.neg_neg]

theorem cyParityFlip_sq {s : Int} (hs : s * s = 1) :
    cyParityFlip s * cyParityFlip s = 1 := by
  unfold cyParityFlip
  rw [Int.neg_mul_neg, hs]

theorem z2_prod_unit {s1 s2 : Int} (h1 : s1 * s1 = 1) (h2 : s2 * s2 = 1) :
    (s1 * s2) * (s1 * s2) = 1 := by
  rw [Int.mul_assoc s1 s2 (s1 * s2), Int.mul_comm s2 (s1 * s2), Int.mul_assoc s1 s2 s2]
  rw [<- Int.mul_assoc s1 s1 (s2 * s2), h1, h2, Int.one_mul]

theorem pushBehrend_unit_pos (nu : Int) : pushBehrend 1 nu = nu := Int.one_mul nu

theorem pushBehrend_unit_neg (nu : Int) : pushBehrend (-1) nu = -nu := by
  unfold pushBehrend
  rw [Int.neg_mul, Int.one_mul]

theorem pushBehrend_neg_nu (s nu : Int) : pushBehrend s (-nu) = -(pushBehrend s nu) :=
  Int.mul_neg s nu

theorem pushBehrend_add_nu (s n1 n2 : Int) :
    pushBehrend s (n1 + n2) = pushBehrend s n1 + pushBehrend s n2 :=
  Int.mul_add s n1 n2

theorem pushBehrend_zero_nu (s : Int) : pushBehrend s 0 = 0 := Int.mul_zero s

theorem pushBehrend_symm_sq (s nu : Int) :
    pushBehrend s nu * pushBehrend s nu = pushBehrend (-s) nu * pushBehrend (-s) nu := by
  unfold pushBehrend
  rw [Int.neg_mul s nu, Int.neg_mul_neg]

theorem periodOut_zero_eta (hdt : Int) : periodOut 0 hdt = 0 := Int.zero_mul hdt

theorem periodOut_zero_hdt (eta5 : Int) : periodOut eta5 0 = 0 := Int.mul_zero eta5

theorem periodOut_nonneg {eta5 hdt : Int} (h1 : 0 <= eta5) (h2 : 0 <= hdt) :
    0 <= periodOut eta5 hdt :=
  Int.mul_nonneg h1 h2

theorem periodOut_mono_hdt {eta5 h1 h2 : Int} (he : 0 <= eta5) (hh : h1 <= h2) :
    periodOut eta5 h1 <= periodOut eta5 h2 :=
  Int.mul_le_mul_of_nonneg_left hh he

theorem periodOut_add_hdt (eta5 h1 h2 : Int) :
    periodOut eta5 (h1 + h2) = periodOut eta5 h1 + periodOut eta5 h2 :=
  Int.mul_add eta5 h1 h2

theorem pushBehrend_sample : pushBehrend (-1) (-5) = 5 := rfl

theorem periodOut_sample : periodOut 32 3 = 96 := rfl

end CalabiYauBehrendParitySign
