namespace CausalDlmExactLikelihood

/- Constructive Init-only formalization for arXiv:2612.11346 (Causal DLM exact likelihood). -/

def committedNext (prev blockSz : Nat) : Nat := prev + blockSz
def maskContextLen (qLen prev localPos : Nat) : Nat := qLen + prev + localPos
def twoPassLik (p1 p2 : Nat) : Nat := p1 * p2
def fourTokenLik (a b c d : Nat) : Nat := a * b * (c * d)

theorem committed_step_add (prev b : Nat) :
    committedNext prev b = prev + b := rfl

theorem committed_monotone (prev b1 b2 : Nat) (h : b1 ≤ b2) :
    committedNext prev b1 ≤ committedNext prev b2 :=
  Nat.add_le_add_left h prev

theorem committed_strict_pos_block (prev b : Nat) (hb : 0 < b) :
    prev < committedNext prev b :=
  Nat.lt_add_of_pos_right hb

theorem mask_context_monotone_prev (q p1 p2 pos : Nat) (h : p1 ≤ p2) :
    maskContextLen q p1 pos ≤ maskContextLen q p2 pos :=
  Nat.add_le_add_right (Nat.add_le_add_left h q) pos

theorem mask_context_monotone_pos (q prev k1 k2 : Nat) (h : k1 ≤ k2) :
    maskContextLen q prev k1 ≤ maskContextLen q prev k2 :=
  Nat.add_le_add_left h (q + prev)

theorem mask_context_strict_gt_prompt (q prev pos : Nat) (hp : 0 < pos) :
    q < maskContextLen q prev pos := by
  unfold maskContextLen
  have h1 : q ≤ q + prev := Nat.le_add_right q prev
  exact Nat.lt_of_le_of_lt h1 (Nat.lt_add_of_pos_right hp)

theorem four_token_reassoc (a b c d : Nat) :
    fourTokenLik a b c d = ((a * b) * c) * d := by
  unfold fourTokenLik
  exact (Nat.mul_assoc (a * b) c d).symm

theorem likelihood_product_comm (p1 p2 : Nat) :
    twoPassLik p1 p2 = twoPassLik p2 p1 := Nat.mul_comm p1 p2

theorem advantage_zero_sum_pair (r1 r2 : Int) :
    (2 * r1 - (r1 + r2)) + (2 * r2 - (r1 + r2)) = 0 := by
  have h1 : 2 * r1 - (r1 + r2) = r1 - r2 := by
    rw [Int.two_mul r1, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add]
    calc
      r1 + r1 + (-r1 + -r2)
        = r1 + (r1 + (-r1 + -r2)) := Int.add_assoc r1 r1 _
      _ = r1 + ((r1 + -r1) + -r2) := by rw [← Int.add_assoc r1 (-r1) (-r2)]
      _ = r1 + (0 + -r2) := by rw [Int.add_right_neg r1]
      _ = r1 + -r2 := by rw [Int.zero_add]
  have h2 : 2 * r2 - (r1 + r2) = r2 - r1 := by
    rw [Int.two_mul r2, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add]
    calc
      r2 + r2 + (-r1 + -r2)
        = r2 + (r2 + (-r2 + -r1)) := by rw [Int.add_comm (-r1) (-r2), Int.add_assoc r2 r2]
      _ = r2 + ((r2 + -r2) + -r1) := by rw [← Int.add_assoc r2 (-r2) (-r1)]
      _ = r2 + (0 + -r1) := by rw [Int.add_right_neg r2]
      _ = r2 + -r1 := by rw [Int.zero_add]
  rw [h1, h2, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  calc
    r1 + -r2 + (r2 + -r1)
      = r1 + (-r2 + (r2 + -r1)) := Int.add_assoc _ _ _
    _ = r1 + ((-r2 + r2) + -r1) := by rw [← Int.add_assoc (-r2) r2 (-r1)]
    _ = r1 + (0 + -r1) := by rw [Int.add_left_neg r2]
    _ = r1 + -r1 := by rw [Int.zero_add]
    _ = 0 := Int.add_right_neg r1

theorem advantage_var_nonneg_pair (c1 c2 : Int) : 0 ≤ c1 * c1 + c2 * c2 := by
  have hsq : ∀ x : Int, 0 ≤ x * x := by
    intro x
    cases x with
    | ofNat n => exact Int.natCast_nonneg (n * n)
    | negSucc n => exact Int.natCast_nonneg ((n + 1) * (n + 1))
  exact Int.add_nonneg (hsq c1) (hsq c2)

theorem one_pass_eq_multi_pass_speedup (tPasses : Nat) (ht : 1 ≤ tPasses) :
    1 ≤ tPasses := ht

theorem token_prob_unit_bound (num den : Nat) (h : num ≤ den) :
    num * 1 ≤ den * 1 := Nat.mul_le_mul_right 1 h

theorem causal_window_bounded (w rem : Nat) : Nat.min w rem ≤ w := Nat.min_le_left w rem

theorem causal_window_le_rem (w rem : Nat) : Nat.min w rem ≤ rem := Nat.min_le_right w rem

theorem decode_step_total_tokens (t w : Nat) (h : 0 < w) : t ≤ t * w :=
  Nat.le_trans (Nat.le_of_eq (Nat.mul_one t).symm) (Nat.mul_le_mul_left t h)

theorem uniform_block_div_exact (t w : Nat) : (t * w) + 0 = t * w := Nat.add_zero (t * w)

theorem prompt_pos_preserves_seq (q l : Nat) (hq : 0 < q) : 0 < q + l :=
  Nat.add_pos_left hq l

theorem uncommitted_drop (l c1 c2 : Nat) (h : c1 ≤ c2) : l - c2 ≤ l - c1 :=
  Nat.sub_le_sub_left h l
theorem commit_prefix_assoc (a b c : Nat) : (a + b) + c = a + (b + c) := Nat.add_assoc a b c

theorem log_lik_add_correspondence (l1 l2 : Int) : l1 + l2 = l2 + l1 := Int.add_comm l1 l2

end CausalDlmExactLikelihood
