/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11042
  Tian et al. — TAIL Token-Level In-Context Utility Additivity & Attention Bounds
  (20 theorems, Init-only).
-/

namespace TailTokenUtilitySum

def tokUtil (zp zm : Int) : Int := zp - zm

def seqUtil3 (zp1 zm1 zp2 zm2 zp3 zm3 : Int) : Int :=
  tokUtil zp1 zm1 + tokUtil zp2 zm2 + tokUtil zp3 zm3

def attnWeighted (a u : Int) : Int := a * u

theorem tokUtil_zero_gain (z : Int) : tokUtil z z = 0 := by
  unfold tokUtil
  exact Int.sub_self z

theorem tokUtil_nonneg {zp zm : Int} (h : zm <= zp) : 0 <= tokUtil zp zm :=
  Int.sub_nonneg_of_le h

theorem tokUtil_pos {zp zm : Int} (h : zm < zp) : 0 < tokUtil zp zm :=
  Int.sub_pos_of_lt h

theorem tokUtil_antisymm (zp zm : Int) : tokUtil zm zp = -(tokUtil zp zm) := by
  unfold tokUtil
  rw [@Int.neg_sub zp zm]

theorem tokUtil_mono_pos {zp1 zp2 zm : Int} (h : zp1 <= zp2) : tokUtil zp1 zm <= tokUtil zp2 zm :=
  Int.sub_le_sub_right h zm

theorem tokUtil_anti_neg {zp zm1 zm2 : Int} (h : zm1 <= zm2) : tokUtil zp zm2 <= tokUtil zp zm1 :=
  Int.sub_le_sub_left h zp

theorem tokUtil_shift (zp zm c : Int) : tokUtil (zp + c) (zm + c) = tokUtil zp zm := by
  unfold tokUtil
  rw [@Int.sub_eq_add_neg (zp + c) (zm + c), @Int.neg_add zm c]
  rw [Int.add_assoc zp c (-zm + -c), Int.add_comm (-zm) (-c), <- Int.add_assoc c (-c) (-zm)]
  rw [Int.add_right_neg, Int.zero_add, <- @Int.sub_eq_add_neg zp zm]

theorem seqUtil3_sum_split (zp1 zm1 zp2 zm2 zp3 zm3 : Int) :
    seqUtil3 zp1 zm1 zp2 zm2 zp3 zm3 = (zp1 + zp2 + zp3) - (zm1 + zm2 + zm3) := by
  unfold seqUtil3 tokUtil
  have h2 : forall a b c d : Int, (a - b) + (c - d) = (a + c) - (b + d) := by
    intro a b c d
    rw [@Int.sub_eq_add_neg a b, @Int.sub_eq_add_neg c d, @Int.sub_eq_add_neg (a + c) (b + d), @Int.neg_add b d]
    rw [Int.add_assoc a (-b) (c + -d), Int.add_comm (-b) (c + -d), Int.add_assoc c (-d) (-b)]
    rw [Int.add_comm (-d) (-b), <- Int.add_assoc a c (-b + -d)]
  rw [h2 zp1 zm1 zp2 zm2, h2 (zp1 + zp2) (zm1 + zm2) zp3 zm3]

theorem seqUtil3_zero_all (z1 z2 z3 : Int) : seqUtil3 z1 z1 z2 z2 z3 z3 = 0 := by
  rw [seqUtil3_sum_split, Int.sub_self]

theorem seqUtil3_nonneg {zp1 zm1 zp2 zm2 zp3 zm3 : Int}
    (h1 : zm1 <= zp1) (h2 : zm2 <= zp2) (h3 : zm3 <= zp3) :
    0 <= seqUtil3 zp1 zm1 zp2 zm2 zp3 zm3 := by
  unfold seqUtil3
  exact Int.add_nonneg (Int.add_nonneg (tokUtil_nonneg h1) (tokUtil_nonneg h2)) (tokUtil_nonneg h3)

theorem seqUtil3_mono {zp1 zm1 zp2 zm2 zp3 zm3 qp1 qp2 qp3 : Int}
    (h1 : zp1 <= qp1) (h2 : zp2 <= qp2) (h3 : zp3 <= qp3) :
    seqUtil3 zp1 zm1 zp2 zm2 zp3 zm3 <= seqUtil3 qp1 zm1 qp2 zm2 qp3 zm3 := by
  unfold seqUtil3
  exact Int.add_le_add (Int.add_le_add (tokUtil_mono_pos h1) (tokUtil_mono_pos h2)) (tokUtil_mono_pos h3)

theorem attnWeighted_nonneg {a u : Int} (ha : 0 <= a) (hu : 0 <= u) :
    0 <= attnWeighted a u :=
  Int.mul_nonneg ha hu

theorem attnWeighted_le_full {a u m : Int} (ha : a <= m) (hu : 0 <= u) :
    attnWeighted a u <= m * u := by
  unfold attnWeighted
  exact Int.mul_le_mul_of_nonneg_right ha hu

theorem attnWeighted_unit (u : Int) : attnWeighted 1 u = u := by
  unfold attnWeighted
  exact Int.one_mul u

theorem attnWeighted_zero (u : Int) : attnWeighted 0 u = 0 := by
  unfold attnWeighted
  exact Int.zero_mul u

theorem attnWeighted_add_a (a1 a2 u : Int) :
    attnWeighted (a1 + a2) u = attnWeighted a1 u + attnWeighted a2 u := by
  unfold attnWeighted
  exact Int.add_mul a1 a2 u

theorem attnWeighted_add_u (a u1 u2 : Int) :
    attnWeighted a (u1 + u2) = attnWeighted a u1 + attnWeighted a u2 := by
  unfold attnWeighted
  exact Int.mul_add a u1 u2

theorem attnWeighted_mono_a {a1 a2 u : Int} (ha : a1 <= a2) (hu : 0 <= u) :
    attnWeighted a1 u <= attnWeighted a2 u :=
  Int.mul_le_mul_of_nonneg_right ha hu

theorem attnWeighted_mono_u {a u1 u2 : Int} (ha : 0 <= a) (hu : u1 <= u2) :
    attnWeighted a u1 <= attnWeighted a u2 :=
  Int.mul_le_mul_of_nonneg_left hu ha

theorem seqUtil3_swap_pos (zp1 zm1 zp2 zm2 zp3 zm3 : Int) :
    seqUtil3 zp1 zm1 zp2 zm2 zp3 zm3 + seqUtil3 zm1 zp1 zm2 zp2 zm3 zp3 = 0 := by
  rw [seqUtil3_sum_split, seqUtil3_sum_split]
  rw [@Int.neg_sub (zp1 + zp2 + zp3) (zm1 + zm2 + zm3) |> Eq.symm]
  exact Int.add_right_neg ((zp1 + zp2 + zp3) - (zm1 + zm2 + zm3))

end TailTokenUtilitySum
