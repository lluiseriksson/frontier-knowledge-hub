/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11670
  Li et al. — QuestSeg Curriculum Difficulty Curve and Consensus Bounds
  (20 theorems, Init-only).
-/

namespace QuestsegSelfEvolutionDifficulty

def diffKern (c s : Int) : Int := 4 * c * (s - c)

def segReward (valid matchMask : Bool) : Int :=
  if valid then (if matchMask then 1 else 0) else -1

theorem qs_sq_nonneg (u : Int) : 0 <= u * u := by
  cases (inferInstance : Decidable (0 <= u)) with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse hn =>
    have hneg : 0 <= -u := Int.neg_nonneg_of_nonpos (Int.le_of_lt (Int.lt_of_not_ge hn))
    have hm : 0 <= (-u) * (-u) := Int.mul_nonneg hneg hneg
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem diffKern_nonneg {c s : Int} (hc : 0 <= c) (hs : c <= s) :
    0 <= diffKern c s :=
  Int.mul_nonneg (Int.mul_nonneg (by decide) hc) (Int.sub_nonneg_of_le hs)

theorem diffKern_zero_left (s : Int) : diffKern 0 s = 0 := by
  unfold diffKern
  rw [Int.mul_zero, Int.zero_mul]

theorem diffKern_zero_right (s : Int) : diffKern s s = 0 := by
  unfold diffKern
  rw [Int.sub_self s, Int.mul_zero]

theorem diffKern_symm (c s : Int) : diffKern (s - c) s = diffKern c s := by
  unfold diffKern
  have hid : s - (s - c) = c := by
    rw [@Int.sub_eq_add_neg s (s - c), @Int.sub_eq_add_neg s c, Int.neg_add, Int.neg_neg]
    rw [<- Int.add_assoc s (-s) c, Int.add_right_neg, Int.zero_add]
  rw [hid, Int.mul_assoc 4 (s - c) c, Int.mul_comm (s - c) c, <- Int.mul_assoc 4 c (s - c)]

theorem diffKern_gap_sq (c s : Int) :
    s * s - diffKern c s = (2 * c - s) * (2 * c - s) := by
  unfold diffKern
  rw [@Int.sub_eq_add_neg (2 * c) s, Int.add_mul (2 * c) (-s) (2 * c + -s)]
  rw [@Int.mul_add (2 * c) (2 * c) (-s), @Int.mul_add (-s) (2 * c) (-s)]
  rw [Int.neg_mul, Int.mul_neg, Int.mul_neg, Int.neg_mul s s, Int.neg_neg]
  have h1 : (2 * c) * (2 * c) = 4 * (c * c) := by
    rw [Int.mul_assoc 2 c (2 * c), Int.mul_comm c (2 * c), Int.mul_assoc 2 c c, <- Int.mul_assoc 2 2 (c * c)]
    rfl
  have h2 : (2 * c) * s = 2 * (c * s) := Int.mul_assoc 2 c s
  have h3 : s * (2 * c) = 2 * (c * s) := by rw [Int.mul_comm s (2 * c), h2]
  rw [h1, h2, h3]
  rw [Int.mul_sub (4 * c) s c, Int.mul_assoc 4 c s, Int.mul_assoc 4 c c]
  rw [@Int.sub_eq_add_neg (4 * (c * s)) (4 * (c * c)), @Int.sub_eq_add_neg (s * s) _]
  rw [Int.neg_add, Int.neg_neg]
  rw [Int.add_comm (-(4 * (c * s))) (4 * (c * c))]
  rw [<- Int.add_assoc (s * s) (4 * (c * c)) (-(4 * (c * s)))]
  have h4cs : 4 * (c * s) = (2 * (c * s)) + (2 * (c * s)) := by
    have ht : (4 : Int) = 2 + 2 := rfl
    rw [ht, Int.add_mul 2 2 (c * s)]
  rw [h4cs, @Int.neg_add (2 * (c * s)) (2 * (c * s))]
  -- Match LHS and RHS cleanly via commutativity/associativity
  rw [Int.add_comm (s * s) (4 * (c * c))]
  rw [Int.add_assoc (4 * (c * c)) (s * s) (-(2 * (c * s)) + -(2 * (c * s)))]
  rw [Int.add_comm (s * s) (-(2 * (c * s)) + -(2 * (c * s)))]
  rw [Int.add_assoc (-(2 * (c * s))) (-(2 * (c * s))) (s * s)]
  rw [<- Int.add_assoc (4 * (c * c)) (-(2 * (c * s))) (-(2 * (c * s)) + s * s)]

theorem diffKern_le_sq (c s : Int) : diffKern c s <= s * s := by
  have hnn : 0 <= s * s - diffKern c s := by
    rw [diffKern_gap_sq]
    exact qs_sq_nonneg _
  exact Int.le_of_sub_nonneg hnn

theorem diffKern_at_half (h : Int) : diffKern h (2 * h) = 4 * (h * h) := by
  unfold diffKern
  rw [Int.two_mul h, Int.add_sub_cancel, Int.mul_assoc 4 h h]

theorem segReward_valid_match : segReward true true = 1 := rfl

theorem segReward_valid_miss : segReward true false = 0 := rfl

theorem segReward_invalid (m : Bool) : segReward false m = -1 := rfl

theorem segReward_ge_neg1 (v m : Bool) : -1 <= segReward v m := by
  cases v <;> cases m <;> decide

theorem segReward_le_one (v m : Bool) : segReward v m <= 1 := by
  cases v <;> cases m <;> decide

theorem majority_double_half (c s : Int) (h : s - c <= c) : s <= 2 * c := by
  rw [Int.two_mul c]
  have h1 := Int.add_le_add_right h c
  rw [Int.sub_add_cancel] at h1
  exact h1

theorem majority_half_equiv {c s : Int} (h : s <= 2 * c) : s - c <= c := by
  rw [@Int.sub_eq_add_neg s c]
  have h2 : s <= c + c := by rw [<- Int.two_mul c]; exact h
  have h3 := Int.add_le_add_right h2 (-c)
  rw [Int.add_assoc c c (-c), Int.add_right_neg, Int.add_zero] at h3
  exact h3

theorem diffKern_sample_max : diffKern 5 10 = 100 := rfl

theorem diffKern_sample_quarter : diffKern 2 8 = 48 := rfl

theorem diffKern_sample_zero : diffKern 0 10 = 0 := rfl

theorem segReward_sample_hit : segReward true true = 1 := rfl

theorem majority_sample_ok : (60 : Int) <= 2 * 35 := by decide

end QuestsegSelfEvolutionDifficulty
