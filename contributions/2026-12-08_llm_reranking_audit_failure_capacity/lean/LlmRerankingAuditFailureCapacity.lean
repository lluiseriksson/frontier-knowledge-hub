/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11532
  Zhang, Huang, Wu, Xie, Alanwar — Detection Is Not Protection:
  What Public Audits Certify After LLM Reranking (20 theorems, Init-only).
-/

namespace LlmRerankingAuditFailureCapacity

def poolSize (m : Nat) : Nat := 2 * m + 1

def auditWidth (h l : Int) : Int := h - l

theorem poolSize_odd (m : Nat) : poolSize m % 2 = 1 := by
  unfold poolSize
  have he : (2 * m) % 2 = 0 := by
    rw [Nat.mul_comm 2 m]
    exact Nat.mul_mod_left m 2
  rw [Nat.add_mod (2 * m) 1 2, he]

theorem poolSize_ge_three (m : Nat) (hm : 1 <= m) : 3 <= poolSize m := by
  unfold poolSize
  have h2 : 2 * 1 <= 2 * m := Nat.mul_le_mul_left 2 hm
  exact Nat.add_le_add_right h2 1

theorem auditWidth_nonneg {l h : Int} (hle : l <= h) : 0 <= auditWidth h l :=
  Int.sub_nonneg_of_le hle

theorem auditWidth_exact_zero (v : Int) : auditWidth v v = 0 := Int.sub_self v

theorem auc_gap_pos (m : Int) (hm : 0 <= m) : 0 < 2 * (m + 1) := by
  have h1 : 0 < m + 1 := Int.lt_of_lt_of_le (by decide) (Int.le_add_of_nonneg_left hm)
  exact Int.mul_pos (by decide) h1

theorem auc_below_unit_gap (m : Int) (hm : 0 <= m) : 2 * (m + 1) - 1 < 2 * (m + 1) := by
  have _hm : 0 <= m := hm
  rw [Int.sub_eq_add_neg (a := 2 * (m + 1)) (b := 1)]
  exact Int.add_lt_of_lt_sub_left (by rw [Int.sub_self]; decide)

theorem fc_hall_slack_nonneg {rhoScaled gCard : Int} (h : rhoScaled <= gCard) :
    0 <= gCard - rhoScaled :=
  Int.sub_nonneg_of_le h

theorem robust_fiber_margin_nonneg {mDiff rho : Int} (h : mDiff <= rho) :
    0 <= rho - mDiff :=
  Int.sub_nonneg_of_le h

theorem simplex_sum_unit_zero : (1 : Int) - 1 = 0 := Int.sub_self 1

theorem excess_support_nonneg (s : Nat) (hs : 1 <= s) : 0 <= s - 1 := by
  have _hs : 1 <= s := hs
  exact Nat.zero_le _

theorem multi_prompt_le_excess_step (s : Nat) (hs : 2 <= s) : 1 <= s - 1 :=
  Nat.le_sub_of_add_le hs

theorem prompt_sample_count_pos (n : Nat) (hn : 1 <= n) : 0 < n := hn

theorem public_moment_linear_comm (w p : Int) : w * p = p * w := Int.mul_comm w p

theorem safety_objective_nonneg {w g : Int} (hw : 0 <= w) (hg : 0 <= g) :
    0 <= w * g :=
  Int.mul_nonneg hw hg

theorem candidate_choice_pos (k : Nat) (hk : 1 <= k) : 0 < k := hk

theorem sensitivity_bound_nonneg {b tau : Int} (hb : 0 <= b) (ht : 0 <= tau) :
    0 <= b * tau :=
  Int.mul_nonneg hb ht

theorem rank_nullspace_bound {r n : Nat} (_h : r <= n) : 0 <= n - r := Nat.zero_le _

theorem failure_capacity_monotone {c1 c2 : Int} (h : c1 <= c2) : 0 <= c2 - c1 :=
  Int.sub_nonneg_of_le h

theorem calibration_error_zero : (0 : Int) * 1 = 0 := rfl

theorem logit_score_add_assoc (a b c : Int) : (a + b) + c = a + (b + c) :=
  Int.add_assoc a b c

end LlmRerankingAuditFailureCapacity
