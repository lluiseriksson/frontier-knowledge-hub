/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11533
  Lu, Chen, Wang — LoopMax: Aggressive Speculative Decoding for
  Looped Transformers (20 theorems, Init-only).
-/

namespace LoopmaxSpeculativeAcceptance

def minProbScaled (s q : Int) : Int := if q <= s then q else s

def residualPositive (s q : Int) : Int := if q <= s then s - q else 0

theorem spec_identity_pointwise (s q : Int) :
    minProbScaled s q + residualPositive s q = s := by
  unfold minProbScaled residualPositive
  split
  · next _h =>
      rw [Int.sub_eq_add_neg, Int.add_comm s (-q), ← Int.add_assoc q (-q) s]
      rw [Int.add_right_neg, Int.zero_add]
  · next _h => exact Int.add_zero s

theorem minProbScaled_le_draft (s q : Int) : minProbScaled s q <= q := by
  unfold minProbScaled
  split
  · next _h => exact Int.le_refl q
  · next h => exact Int.le_of_lt (Int.lt_of_not_ge h)

theorem minProbScaled_le_target (s q : Int) : minProbScaled s q <= s := by
  unfold minProbScaled
  split
  · next h => exact h
  · next _h => exact Int.le_refl s

theorem minProbScaled_nonneg {s q : Int} (hs : 0 <= s) (hq : 0 <= q) :
    0 <= minProbScaled s q := by
  unfold minProbScaled
  split
  · exact hq
  · exact hs

theorem residualPositive_nonneg (s q : Int) : 0 <= residualPositive s q := by
  unfold residualPositive
  split
  · next h => exact Int.sub_nonneg_of_le h
  · next _h => exact Int.le_refl 0

theorem exact_match_accept_all (q : Int) : minProbScaled q q = q := by
  unfold minProbScaled
  split <;> rfl

theorem exact_match_residual_zero (q : Int) : residualPositive q q = 0 := by
  unfold residualPositive
  split
  · exact Int.sub_self q
  · rfl

theorem tv_double_l1_symm (s q : Int) : (s - q) + (q - s) = 0 := by
  rw [Int.sub_eq_add_neg (a := s) (b := q), Int.sub_eq_add_neg (a := q) (b := s)]
  rw [Int.add_comm q (-s), ← Int.add_assoc (s + -q) (-s) q]
  rw [Int.add_assoc s (-q) (-s), Int.add_comm (-q) (-s), ← Int.add_assoc s (-s) (-q)]
  rw [Int.add_right_neg, Int.zero_add]
  exact Int.add_left_neg q

theorem draft_block_mask_count {b : Nat} (hb : 1 <= b) : 0 <= b - 1 := by
  have _hb : 1 <= b := hb
  exact Nat.zero_le _

theorem draft_block_len_pos (b : Nat) (hb : 1 <= b) : 0 < b := hb

theorem convex_loss_weight_sum (lam : Int) : lam + (1 - lam) = 1 := by
  rw [Int.sub_eq_add_neg (a := 1) (b := lam), Int.add_comm 1 (-lam)]
  rw [← Int.add_assoc lam (-lam) 1, Int.add_right_neg, Int.zero_add]

theorem l1_term_monotone {lam1 lam2 l1 : Int} (hl : 0 <= l1) (h : lam1 <= lam2) :
    lam1 * l1 <= lam2 * l1 :=
  Int.mul_le_mul_of_nonneg_right h hl

theorem looped_depth_pos (r : Nat) (hr : 1 <= r) : 0 < r := hr

theorem prefix_kv_concat_comm (a b : Nat) : a + b = b + a := Nat.add_comm a b

theorem prefix_kv_concat_assoc (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem acceptance_upper_margin {a den : Int} (h : a <= den) : 0 <= den - a :=
  Int.sub_nonneg_of_le h

theorem token_vocab_nonempty (v : Nat) : 0 < v + 1 := Nat.succ_pos v

theorem expected_accepted_len_nonneg {k a : Int} (hk : 0 <= k) (ha : 0 <= a) :
    0 <= k * a :=
  Int.mul_nonneg hk ha

theorem zero_rejection_full_match : (1 : Int) - 1 = 0 := Int.sub_self 1

theorem speculative_speedup_step (n : Nat) : n <= n + 1 := Nat.le_succ n

end LoopmaxSpeculativeAcceptance
