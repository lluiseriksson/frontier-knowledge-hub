/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11262
  Acevedo, Biroli, Laio & Baroni — Coarse-Grain Two-Point Lagrange Cauchy-Schwarz
  (20 theorems, Init-only).
-/

namespace LlmCoarseGrainAutocorr

def normSq2 (u1 u2 : Int) : Int := u1 * u1 + u2 * u2

def dot2 (u1 u2 v1 v2 : Int) : Int := u1 * v1 + u2 * v2

def det2 (u1 u2 v1 v2 : Int) : Int := u1 * v2 - u2 * v1

def coarseSum2 (x0 x1 : Int) : Int := x0 + x1

theorem llm_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem add4_swap23 (p q r s : Int) : (p + q) + (r + s) = (p + r) + (q + s) := by
  rw [Int.add_assoc p q (r + s), <- Int.add_assoc q r s, Int.add_comm q r]
  rw [Int.add_assoc r q s, <- Int.add_assoc p r (q + s)]

theorem cancel_two_cross (A B C D M : Int) :
    (A + D) + (B + C) = ((A + M) + (M + C)) + ((D + -M) + (-M + B)) := by
  rw [Int.add_comm M C, add4_swap23 A M C M]
  rw [Int.add_comm (-M) B, add4_swap23 D (-M) B (-M)]
  rw [add4_swap23 (A + C) (M + M) (D + B) (-M + -M)]
  have hm : (M + M) + (-M + -M) = 0 := by
    rw [add4_swap23 M M (-M) (-M), Int.add_right_neg, Int.zero_add]
  rw [hm, Int.add_zero, add4_swap23 A C D B, Int.add_comm C B]

theorem lagrange_2d (u1 u2 v1 v2 : Int) :
    normSq2 u1 u2 * normSq2 v1 v2 = dot2 u1 u2 v1 v2 * dot2 u1 u2 v1 v2 + det2 u1 u2 v1 v2 * det2 u1 u2 v1 v2 := by
  unfold normSq2 dot2 det2
  rw [Int.add_mul (u1 * u1) (u2 * u2) (v1 * v1 + v2 * v2)]
  rw [Int.mul_add (u1 * u1) (v1 * v1) (v2 * v2), Int.mul_add (u2 * u2) (v1 * v1) (v2 * v2)]
  rw [Int.add_mul (u1 * v1) (u2 * v2) (u1 * v1 + u2 * v2)]
  rw [Int.mul_add (u1 * v1) (u1 * v1) (u2 * v2), Int.mul_add (u2 * v2) (u1 * v1) (u2 * v2)]
  rw [@Int.sub_eq_add_neg (u1 * v2) (u2 * v1)]
  rw [Int.add_mul (u1 * v2) (-(u2 * v1)) (u1 * v2 + -(u2 * v1))]
  rw [Int.mul_add (u1 * v2) (u1 * v2) (-(u2 * v1)), Int.mul_add (-(u2 * v1)) (u1 * v2) (-(u2 * v1))]
  have ha1 : (u1 * u1) * (v1 * v1) = (u1 * v1) * (u1 * v1) := by
    rw [Int.mul_assoc u1 u1 (v1 * v1), <- Int.mul_assoc u1 v1 v1, Int.mul_comm (u1 * v1) v1, <- Int.mul_assoc u1 v1 (u1 * v1)]
  have ha2 : (u1 * u1) * (v2 * v2) = (u1 * v2) * (u1 * v2) := by
    rw [Int.mul_assoc u1 u1 (v2 * v2), <- Int.mul_assoc u1 v2 v2, Int.mul_comm (u1 * v2) v2, <- Int.mul_assoc u1 v2 (u1 * v2)]
  have ha3 : (u2 * u2) * (v1 * v1) = (u2 * v1) * (u2 * v1) := by
    rw [Int.mul_assoc u2 u2 (v1 * v1), <- Int.mul_assoc u2 v1 v1, Int.mul_comm (u2 * v1) v1, <- Int.mul_assoc u2 v1 (u2 * v1)]
  have ha4 : (u2 * u2) * (v2 * v2) = (u2 * v2) * (u2 * v2) := by
    rw [Int.mul_assoc u2 u2 (v2 * v2), <- Int.mul_assoc u2 v2 v2, Int.mul_comm (u2 * v2) v2, <- Int.mul_assoc u2 v2 (u2 * v2)]
  have hc1 : (u1 * v1) * (u2 * v2) = ((u1 * u2) * v1) * v2 := by
    rw [<- Int.mul_assoc (u1 * v1) u2 v2, Int.mul_assoc u1 v1 u2, Int.mul_comm v1 u2, <- Int.mul_assoc u1 u2 v1]
  have hc2 : (u2 * v2) * (u1 * v1) = ((u1 * u2) * v1) * v2 := by
    rw [Int.mul_comm (u2 * v2) (u1 * v1)]
    exact hc1
  have hc3 : (u1 * v2) * (-(u2 * v1)) = -(((u1 * u2) * v1) * v2) := by
    rw [Int.mul_neg (u1 * v2) (u2 * v1), <- Int.mul_assoc (u1 * v2) u2 v1]
    rw [Int.mul_assoc u1 v2 u2, Int.mul_comm v2 u2, <- Int.mul_assoc u1 u2 v2]
    rw [Int.mul_assoc (u1 * u2) v2 v1, Int.mul_comm v2 v1, <- Int.mul_assoc (u1 * u2) v1 v2]
  have hn1 : (-(u2 * v1)) * (u1 * v2) = -(((u1 * u2) * v1) * v2) := by
    rw [Int.neg_mul (u2 * v1) (u1 * v2), Int.mul_comm (u2 * v1) (u1 * v2)]
    rw [<- Int.mul_assoc (u1 * v2) u2 v1, Int.mul_assoc u1 v2 u2, Int.mul_comm v2 u2]
    rw [<- Int.mul_assoc u1 u2 v2, Int.mul_assoc (u1 * u2) v2 v1, Int.mul_comm v2 v1, <- Int.mul_assoc (u1 * u2) v1 v2]
  have hn2 : (-(u2 * v1)) * (-(u2 * v1)) = (u2 * v1) * (u2 * v1) := Int.neg_mul_neg (u2 * v1) (u2 * v1)
  rw [ha1, ha2, ha3, ha4, hc1, hc2, hc3, hn1, hn2]
  exact cancel_two_cross ((u1 * v1) * (u1 * v1)) ((u2 * v1) * (u2 * v1)) ((u2 * v2) * (u2 * v2)) ((u1 * v2) * (u1 * v2)) (((u1 * u2) * v1) * v2)

theorem cauchy_schwarz_2d (u1 u2 v1 v2 : Int) :
    dot2 u1 u2 v1 v2 * dot2 u1 u2 v1 v2 <= normSq2 u1 u2 * normSq2 v1 v2 := by
  rw [lagrange_2d]
  exact Int.le_add_of_nonneg_right (llm_sq_nonneg (det2 u1 u2 v1 v2))

theorem cs_slack_nonneg (u1 u2 v1 v2 : Int) :
    0 <= normSq2 u1 u2 * normSq2 v1 v2 - dot2 u1 u2 v1 v2 * dot2 u1 u2 v1 v2 :=
  Int.sub_nonneg_of_le (cauchy_schwarz_2d u1 u2 v1 v2)

theorem cs_parallel_exact (u1 u2 : Int) :
    dot2 u1 u2 u1 u2 * dot2 u1 u2 u1 u2 = normSq2 u1 u2 * normSq2 u1 u2 := by
  rw [lagrange_2d u1 u2 u1 u2]
  unfold det2
  rw [Int.mul_comm u2 u1, Int.sub_self, Int.mul_zero, Int.add_zero]

theorem normSq2_nonneg (u1 u2 : Int) : 0 <= normSq2 u1 u2 :=
  Int.add_nonneg (llm_sq_nonneg u1) (llm_sq_nonneg u2)

theorem normSq2_symm (u1 u2 : Int) : normSq2 u1 u2 = normSq2 u2 u1 :=
  Int.add_comm (u1 * u1) (u2 * u2)

theorem normSq2_neg (u1 u2 : Int) : normSq2 (-u1) (-u2) = normSq2 u1 u2 := by
  unfold normSq2
  rw [Int.neg_mul_neg, Int.neg_mul_neg]

theorem dot2_symm (u1 u2 v1 v2 : Int) : dot2 u1 u2 v1 v2 = dot2 v1 v2 u1 u2 := by
  unfold dot2
  rw [Int.mul_comm u1 v1, Int.mul_comm u2 v2]

theorem dot2_diag (u1 u2 : Int) : dot2 u1 u2 u1 u2 = normSq2 u1 u2 := rfl

theorem det2_antisymm (u1 u2 v1 v2 : Int) : det2 u1 u2 v1 v2 = -(det2 v1 v2 u1 u2) := by
  unfold det2
  rw [Int.mul_comm u1 v2, Int.mul_comm u2 v1, <- Int.neg_sub (v1 * u2) (v2 * u1)]

theorem det2_self (u1 u2 : Int) : det2 u1 u2 u1 u2 = 0 := by
  unfold det2
  rw [Int.mul_comm u2 u1, Int.sub_self]

theorem coarseSum2_comm (x0 x1 : Int) : coarseSum2 x0 x1 = coarseSum2 x1 x0 :=
  Int.add_comm x0 x1

theorem coarseSum2_const (c : Int) : coarseSum2 c c = 2 * c :=
  (Int.two_mul c).symm

theorem coarseSum2_mono {a1 a2 b1 b2 : Int} (ha : a1 <= a2) (hb : b1 <= b2) :
    coarseSum2 a1 b1 <= coarseSum2 a2 b2 :=
  Int.add_le_add ha hb

theorem normSq2_sample : normSq2 3 4 = 25 := rfl

theorem dot2_sample : dot2 3 4 1 2 = 11 := rfl

theorem cs_slack_sample : normSq2 3 4 * normSq2 1 2 - dot2 3 4 1 2 * dot2 3 4 1 2 = 4 := rfl

end LlmCoarseGrainAutocorr
