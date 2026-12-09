/-
  arXiv:2612.10774 — RegGraft CKA Cauchy-Schwarz & Index Alignment Laws
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace ReggraftCkaIndexMap

def dot2 (a1 a2 b1 b2 : Int) : Int := a1 * b1 + a2 * b2
def norm2Sq (a1 a2 : Int) : Int := a1 * a1 + a2 * a2
def ckaDefect (a1 a2 b1 b2 : Int) : Int :=
  norm2Sq a1 a2 * norm2Sq b1 b2 - dot2 a1 a2 b1 b2 * dot2 a1 a2 b1 b2
def graftMap (aS aT r : Int) : Int := aS + (r - aT)

private theorem sq_nonneg_int (x : Int) : 0 <= x * x := by
  rcases Int.le_total 0 x with h | h
  · exact Int.mul_nonneg h h
  · have hn : 0 <= -x := Int.neg_nonneg.mpr h
    have hm : 0 <= (-x) * (-x) := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hm
    exact hm

private theorem add_right_cancel_sub (a b z : Int) : (a + z) - (b + z) = a - b := by
  rw [Int.sub_eq_add_neg, Int.neg_add]
  rw [Int.add_comm (-b) (-z), Int.add_assoc a z (-z + -b)]
  rw [← Int.add_assoc z (-z) (-b), Int.add_right_neg, Int.zero_add, ← Int.sub_eq_add_neg]

private theorem two_by_two_cross_sq (a1 a2 b1 b2 : Int) :
    (a1 * b2 - a2 * b1) * (a1 * b2 - a2 * b1) =
      (a1 * b2 * (a1 * b2) + a2 * b1 * (a2 * b1)) - 2 * (a1 * b2 * (a2 * b1)) := by
  rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm (a2 * b1) (a1 * b2)]
  rw [Int.two_mul (a1 * b2 * (a2 * b1))]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  rw [Int.neg_add, Int.neg_neg]
  rw [Int.add_assoc (a1 * b2 * (a1 * b2)) (-(a1 * b2 * (a2 * b1))) (-(a1 * b2 * (a2 * b1)) + a2 * b1 * (a2 * b1))]
  rw [← Int.add_assoc (-(a1 * b2 * (a2 * b1))) (-(a1 * b2 * (a2 * b1))) (a2 * b1 * (a2 * b1))]
  rw [Int.add_comm (-(a1 * b2 * (a2 * b1)) + -(a1 * b2 * (a2 * b1))) (a2 * b1 * (a2 * b1))]
  rw [← Int.add_assoc (a1 * b2 * (a1 * b2)) (a2 * b1 * (a2 * b1)) (-(a1 * b2 * (a2 * b1)) + -(a1 * b2 * (a2 * b1)))]
  have hn : -(a1 * b2 * (a2 * b1)) + -(a1 * b2 * (a2 * b1)) = -(a1 * b2 * (a2 * b1) + a1 * b2 * (a2 * b1)) :=
    (Int.neg_add).symm
  rw [hn]

private theorem mul_pair_swap (a1 a2 b1 b2 : Int) :
    (a1 * b1) * (a2 * b2) = (a1 * b2) * (a2 * b1) := by
  rw [Int.mul_assoc a1 b1 (a2 * b2), Int.mul_assoc a1 b2 (a2 * b1)]
  have h : b1 * (a2 * b2) = b2 * (a2 * b1) := by
    rw [Int.mul_comm a2 b2, ← Int.mul_assoc b1 b2 a2, Int.mul_comm b1 b2, Int.mul_assoc b2 b1 a2, Int.mul_comm b1 a2]
  rw [h]

private theorem sq_mul_sq (a b : Int) : (a * a) * (b * b) = (a * b) * (a * b) := by
  rw [Int.mul_assoc a a (b * b), Int.mul_comm a (b * b), Int.mul_assoc b b a]
  rw [← Int.mul_assoc a b (b * a), Int.mul_comm b a]

private theorem norm_prod_expand (a1 a2 b1 b2 : Int) :
    (a1 * a1 + a2 * a2) * (b1 * b1 + b2 * b2) =
      (a1 * b2 * (a1 * b2) + a2 * b1 * (a2 * b1)) + (a1 * b1 * (a1 * b1) + a2 * b2 * (a2 * b2)) := by
  rw [Int.add_mul, Int.mul_add (a1 * a1), Int.mul_add (a2 * a2)]
  rw [sq_mul_sq a1 b1, sq_mul_sq a1 b2, sq_mul_sq a2 b1, sq_mul_sq a2 b2]
  rw [Int.add_assoc (a1 * b1 * (a1 * b1)) (a1 * b2 * (a1 * b2)) (a2 * b1 * (a2 * b1) + a2 * b2 * (a2 * b2))]
  rw [Int.add_comm (a1 * b1 * (a1 * b1)) (a1 * b2 * (a1 * b2) + (a2 * b1 * (a2 * b1) + a2 * b2 * (a2 * b2)))]
  rw [← Int.add_assoc (a1 * b2 * (a1 * b2)) (a2 * b1 * (a2 * b1)) (a2 * b2 * (a2 * b2))]
  rw [Int.add_assoc (a1 * b2 * (a1 * b2) + a2 * b1 * (a2 * b1)) (a2 * b2 * (a2 * b2)) (a1 * b1 * (a1 * b1))]
  rw [Int.add_comm (a2 * b2 * (a2 * b2)) (a1 * b1 * (a1 * b1))]

theorem cka_defect_lagrange (a1 a2 b1 b2 : Int) :
    ckaDefect a1 a2 b1 b2 = (a1 * b2 - a2 * b1) * (a1 * b2 - a2 * b1) := by
  unfold ckaDefect norm2Sq dot2
  rw [norm_prod_expand]
  have hd : (a1 * b1 + a2 * b2) * (a1 * b1 + a2 * b2) =
      2 * (a1 * b2 * (a2 * b1)) + (a1 * b1 * (a1 * b1) + a2 * b2 * (a2 * b2)) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm (a2 * b2) (a1 * b1)]
    rw [mul_pair_swap a1 a2 b1 b2]
    rw [Int.add_assoc (a1 * b1 * (a1 * b1)) (a1 * b2 * (a2 * b1)) (a1 * b2 * (a2 * b1) + a2 * b2 * (a2 * b2))]
    rw [← Int.add_assoc (a1 * b2 * (a2 * b1)) (a1 * b2 * (a2 * b1)) (a2 * b2 * (a2 * b2))]
    rw [← Int.two_mul (a1 * b2 * (a2 * b1))]
    rw [Int.add_comm (a1 * b1 * (a1 * b1)) (2 * (a1 * b2 * (a2 * b1)) + a2 * b2 * (a2 * b2))]
    rw [Int.add_assoc (2 * (a1 * b2 * (a2 * b1))) (a2 * b2 * (a2 * b2)) (a1 * b1 * (a1 * b1))]
    rw [Int.add_comm (a2 * b2 * (a2 * b2)) (a1 * b1 * (a1 * b1))]
  rw [hd, add_right_cancel_sub, two_by_two_cross_sq]

theorem cka_defect_nonneg (a1 a2 b1 b2 : Int) : 0 <= ckaDefect a1 a2 b1 b2 := by
  rw [cka_defect_lagrange]
  exact sq_nonneg_int (a1 * b2 - a2 * b1)

theorem cka_cauchy_schwarz (a1 a2 b1 b2 : Int) :
    dot2 a1 a2 b1 b2 * dot2 a1 a2 b1 b2 <= norm2Sq a1 a2 * norm2Sq b1 b2 := by
  exact Int.sub_nonneg.mp (cka_defect_nonneg a1 a2 b1 b2)

theorem cka_defect_collinear (a1 a2 k : Int) :
    ckaDefect a1 a2 (k * a1) (k * a2) = 0 := by
  rw [cka_defect_lagrange]
  have h : a1 * (k * a2) - a2 * (k * a1) = 0 := by
    rw [← Int.mul_assoc a1 k a2, Int.mul_comm a1 k, Int.mul_assoc k a1 a2]
    rw [← Int.mul_assoc a2 k a1, Int.mul_comm a2 k, Int.mul_assoc k a2 a1, Int.mul_comm a2 a1, Int.sub_self]
  rw [h, Int.zero_mul]

theorem cka_defect_symm (a1 a2 b1 b2 : Int) :
    ckaDefect a1 a2 b1 b2 = ckaDefect b1 b2 a1 a2 := by
  unfold ckaDefect
  rw [Int.mul_comm (norm2Sq a1 a2) (norm2Sq b1 b2)]
  have hd : dot2 a1 a2 b1 b2 = dot2 b1 b2 a1 a2 := by
    unfold dot2
    rw [Int.mul_comm a1 b1, Int.mul_comm a2 b2]
  rw [hd]

theorem norm2_sq_nonneg (a1 a2 : Int) : 0 <= norm2Sq a1 a2 :=
  Int.add_nonneg (sq_nonneg_int a1) (sq_nonneg_int a2)

theorem norm2_sq_symm (a1 a2 : Int) : norm2Sq a1 a2 = norm2Sq a2 a1 :=
  Int.add_comm (a1 * a1) (a2 * a2)

theorem dot2_symm (a1 a2 b1 b2 : Int) : dot2 a1 a2 b1 b2 = dot2 b1 b2 a1 a2 := by
  unfold dot2
  rw [Int.mul_comm a1 b1, Int.mul_comm a2 b2]

theorem dot2_self_eq_norm (a1 a2 : Int) : dot2 a1 a2 a1 a2 = norm2Sq a1 a2 := rfl

theorem dot2_scale_left (k a1 a2 b1 b2 : Int) :
    dot2 (k * a1) (k * a2) b1 b2 = k * dot2 a1 a2 b1 b2 := by
  unfold dot2
  rw [Int.mul_assoc k a1 b1, Int.mul_assoc k a2 b2, Int.mul_add]

theorem norm2_sq_scale (k a1 a2 : Int) :
    norm2Sq (k * a1) (k * a2) = k * k * norm2Sq a1 a2 := by
  unfold norm2Sq
  rw [← sq_mul_sq k a1, ← sq_mul_sq k a2, Int.mul_add]

theorem dot2_zero_right (a1 a2 : Int) : dot2 a1 a2 0 0 = 0 := by
  unfold dot2
  rw [Int.mul_zero, Int.mul_zero, Int.add_zero]

theorem cka_defect_zero_right (a1 a2 : Int) : ckaDefect a1 a2 0 0 = 0 := by
  unfold ckaDefect
  have h0 : norm2Sq 0 0 = 0 := rfl
  rw [h0, dot2_zero_right, Int.mul_zero, Int.zero_mul, Int.sub_self]

theorem graft_map_start (aS aT : Int) : graftMap aS aT aT = aS := by
  unfold graftMap
  rw [Int.sub_self, Int.add_zero]

theorem graft_map_offset (aS aT r : Int) : graftMap aS aT (aT + r) = aS + r := by
  unfold graftMap
  rw [Int.add_comm aT r, Int.add_sub_cancel]

theorem graft_map_stride (aS aT r1 r2 : Int) :
    graftMap aS aT r2 - graftMap aS aT r1 = r2 - r1 := by
  unfold graftMap
  rw [Int.add_comm aS (r2 - aT), Int.add_comm aS (r1 - aT), add_right_cancel_sub]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  rw [Int.add_assoc r2 (-aT) (-r1 + aT), Int.add_comm (-r1) aT]
  rw [← Int.add_assoc (-aT) aT (-r1), Int.add_left_neg, Int.zero_add, ← Int.sub_eq_add_neg]

theorem graft_map_monotone {aS aT r1 r2 : Int} (h : r1 <= r2) :
    graftMap aS aT r1 <= graftMap aS aT r2 := by
  unfold graftMap
  exact Int.add_le_add_left (Int.sub_le_sub_right h aT) aS

theorem graft_map_self (a r : Int) : graftMap a a r = r := by
  unfold graftMap
  rw [Int.sub_eq_add_neg, Int.add_comm r (-a), ← Int.add_assoc, Int.add_right_neg, Int.zero_add]

theorem graft_map_roundtrip (aS aT r : Int) :
    graftMap aT aS (graftMap aS aT r) = r := by
  unfold graftMap
  rw [Int.add_comm aS (r - aT), Int.add_sub_cancel, Int.sub_eq_add_neg]
  rw [Int.add_comm r (-aT), ← Int.add_assoc aT (-aT) r, Int.add_right_neg, Int.zero_add]

theorem graft_map_compose (a3 a2 a1 r : Int) :
    graftMap a3 a2 (graftMap a2 a1 r) = graftMap a3 a1 r := by
  unfold graftMap
  rw [Int.add_comm a2 (r - a1), Int.add_sub_cancel]

end ReggraftCkaIndexMap
