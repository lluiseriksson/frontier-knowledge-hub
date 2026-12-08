/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11376
  Bina et al. — Orthogonal Artificial-Noise Null Projector Identities
  (20 theorems, Init-only).
-/

namespace ArtificialNoiseNullProjector

def pPerpEntry2 (n2 hx hy : Int) : Int := n2 - hx * hy

def projBob2 (h1 h2 : Int) : Int :=
  ((h1 * h1 + h2 * h2) - h1 * h1) * h1 + (-(h1 * h2)) * h2

def pPerpTrace2 (h1 h2 : Int) : Int :=
  ((h1 * h1 + h2 * h2) - h1 * h1) + ((h1 * h1 + h2 * h2) - h2 * h2)

theorem an_sq_nonneg (u : Int) : 0 <= u * u := by
  cases (inferInstance : Decidable (0 <= u)) with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse hn =>
    have hneg := Int.neg_nonneg_of_nonpos (Int.le_of_lt (Int.lt_of_not_ge hn))
    have hm := Int.mul_nonneg hneg hneg
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem pPerpEntry2_symm (n2 hx hy : Int) : pPerpEntry2 n2 hx hy = pPerpEntry2 n2 hy hx := by
  unfold pPerpEntry2
  rw [Int.mul_comm hx hy]

theorem pPerp_diag1 (h1 h2 : Int) : (h1 * h1 + h2 * h2) - h1 * h1 = h2 * h2 := by
  rw [Int.add_comm (h1 * h1) (h2 * h2), Int.add_sub_cancel]

theorem pPerp_diag2 (h1 h2 : Int) : (h1 * h1 + h2 * h2) - h2 * h2 = h1 * h1 :=
  Int.add_sub_cancel (h1 * h1) (h2 * h2)

theorem pPerp_diag1_nonneg (h1 h2 : Int) : 0 <= (h1 * h1 + h2 * h2) - h1 * h1 := by
  rw [pPerp_diag1]
  exact an_sq_nonneg h2

theorem pPerp_diag2_nonneg (h1 h2 : Int) : 0 <= (h1 * h1 + h2 * h2) - h2 * h2 := by
  rw [pPerp_diag2]
  exact an_sq_nonneg h1

theorem pPerpTrace2_eq_norm2 (h1 h2 : Int) : pPerpTrace2 h1 h2 = h1 * h1 + h2 * h2 := by
  unfold pPerpTrace2
  rw [pPerp_diag1 h1 h2, pPerp_diag2 h1 h2, Int.add_comm (h2 * h2) (h1 * h1)]

theorem pPerpTrace2_nonneg (h1 h2 : Int) : 0 <= pPerpTrace2 h1 h2 := by
  rw [pPerpTrace2_eq_norm2]
  exact Int.add_nonneg (an_sq_nonneg h1) (an_sq_nonneg h2)

theorem pPerpTrace2_even (h1 h2 : Int) : pPerpTrace2 (-h1) (-h2) = pPerpTrace2 h1 h2 := by
  rw [pPerpTrace2_eq_norm2, pPerpTrace2_eq_norm2, Int.neg_mul_neg h1 h1, Int.neg_mul_neg h2 h2]

theorem projBob2_null (h1 h2 : Int) : projBob2 h1 h2 = 0 := by
  unfold projBob2
  rw [pPerp_diag1 h1 h2, Int.neg_mul (h1 * h2) h2, Int.mul_assoc h1 h2 h2]
  rw [Int.mul_comm (h2 * h2) h1, Int.add_right_neg]

theorem pPerp2_idemp_entry11 (h1 h2 : Int) :
    ((h1 * h1 + h2 * h2) - h1 * h1) * ((h1 * h1 + h2 * h2) - h1 * h1) + (-(h1 * h2)) * (-(h1 * h2)) =
      (h1 * h1 + h2 * h2) * ((h1 * h1 + h2 * h2) - h1 * h1) := by
  rw [pPerp_diag1 h1 h2, Int.neg_mul_neg (h1 * h2) (h1 * h2)]
  rw [Int.mul_assoc h1 h2 (h1 * h2), Int.mul_comm h2 (h1 * h2), Int.mul_assoc h1 h2 h2]
  rw [<- Int.mul_assoc h1 h1 (h2 * h2), <- Int.add_mul (h2 * h2) (h1 * h1) (h2 * h2)]
  rw [Int.add_comm (h2 * h2) (h1 * h1)]

theorem pPerp2_idemp_entry22 (h1 h2 : Int) :
    (-(h1 * h2)) * (-(h1 * h2)) + ((h1 * h1 + h2 * h2) - h2 * h2) * ((h1 * h1 + h2 * h2) - h2 * h2) =
      (h1 * h1 + h2 * h2) * ((h1 * h1 + h2 * h2) - h2 * h2) := by
  rw [pPerp_diag2 h1 h2, Int.neg_mul_neg (h1 * h2) (h1 * h2)]
  rw [Int.mul_assoc h1 h2 (h1 * h2), <- Int.mul_assoc h2 h1 h2, Int.mul_comm h2 h1, Int.mul_assoc h1 h2 h2]
  rw [<- Int.mul_assoc h1 h1 (h2 * h2), <- Int.mul_add (h1 * h1) (h2 * h2) (h1 * h1)]
  rw [Int.add_comm (h2 * h2) (h1 * h1), Int.mul_comm (h1 * h1) (h1 * h1 + h2 * h2)]

theorem pPerp2_idemp_offdiag (h1 h2 : Int) :
    ((h1 * h1 + h2 * h2) - h1 * h1) * (-(h1 * h2)) + (-(h1 * h2)) * ((h1 * h1 + h2 * h2) - h2 * h2) =
      (h1 * h1 + h2 * h2) * (-(h1 * h2)) := by
  rw [pPerp_diag1 h1 h2, pPerp_diag2 h1 h2, Int.mul_neg (h2 * h2) (h1 * h2), Int.neg_mul (h1 * h2) (h1 * h1)]
  rw [Int.mul_comm (h1 * h2) (h1 * h1), <- @Int.neg_add (h2 * h2 * (h1 * h2)) (h1 * h1 * (h1 * h2))]
  rw [<- Int.add_mul (h2 * h2) (h1 * h1) (h1 * h2), Int.add_comm (h2 * h2) (h1 * h1), Int.mul_neg]

theorem anCov_diag_nonneg {q00 p11 : Int} (hq : 0 <= q00) (hp : 0 <= p11) :
    0 <= p11 * q00 * p11 :=
  Int.mul_nonneg (Int.mul_nonneg hp hq) hp

theorem pPerpEntry2_zero_hx (n2 hy : Int) : pPerpEntry2 n2 0 hy = n2 := by
  unfold pPerpEntry2
  rw [Int.zero_mul, Int.sub_zero]

theorem pPerpEntry2_zero_hy (n2 hx : Int) : pPerpEntry2 n2 hx 0 = n2 := by
  unfold pPerpEntry2
  rw [Int.mul_zero, Int.sub_zero]

theorem pPerpTrace2_unit_x : pPerpTrace2 1 0 = 1 := rfl

theorem pPerpTrace2_sample34 : pPerpTrace2 3 4 = 25 := rfl

theorem projBob2_sample : projBob2 3 4 = 0 := rfl

theorem pPerpEntry2_sample : pPerpEntry2 25 3 4 = 13 := rfl

end ArtificialNoiseNullProjector
