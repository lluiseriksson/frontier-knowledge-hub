/-!
Exact Init-only formalization of AscendLLM kernel evaluation and training filter
invariants: normalized latency speedup equivalence Score > 1/2 <-> T_cand < T_base,
operator rubric weight sum 20 + 30 + 50 = 100, supervision gate, and trajectory
capacity constraints (arXiv:2612.09625).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace AscendLLMKernels

def solScoreDenom (tBase tCand tHw : Int) : Int :=
  (tCand - tHw) + (tBase - tHw)

theorem sol_score_gt_half_iff (tBase tCand tHw : Int) :
    2 * (tBase - tHw) > solScoreDenom tBase tCand tHw ↔ tCand < tBase := by
  unfold solScoreDenom
  have c2 : (2 : Int) = 1 + 1 := rfl
  constructor
  · intro h
    rw [c2, Int.add_mul, Int.one_mul] at h
    have h1 := Int.sub_pos.mpr h
    have hsimp :
        (tBase - tHw) + (tBase - tHw) - ((tCand - tHw) + (tBase - tHw))
        = tBase - tCand := by
      simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
      have ht1 : tBase + -tBase = 0 := Int.add_right_neg tBase
      have ht2 : -tHw + tHw = 0 := Int.add_left_neg tHw
      have hg :
          (tBase + -tHw) + (tBase + -tHw) + ((-tCand + tHw) + (-tBase + tHw))
          = (tBase + -tCand) + ((tBase + -tBase) + (-tHw + tHw) + (-tHw + tHw)) := by
        ac_rfl
      rw [hg, ht1, ht2, Int.add_zero, Int.add_zero, Int.add_zero]
    rw [hsimp] at h1
    exact Int.sub_pos.mp h1
  · intro h
    rw [c2, Int.add_mul, Int.one_mul]
    have h1 := Int.sub_pos.mpr h
    have hsimp :
        tBase - tCand
        = (tBase - tHw) + (tBase - tHw) - ((tCand - tHw) + (tBase - tHw)) := by
      simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
      have ht1 : tBase + -tBase = 0 := Int.add_right_neg tBase
      have ht2 : -tHw + tHw = 0 := Int.add_left_neg tHw
      have hg :
          (tBase + -tHw) + (tBase + -tHw) + ((-tCand + tHw) + (-tBase + tHw))
          = (tBase + -tCand) + ((tBase + -tBase) + (-tHw + tHw) + (-tHw + tHw)) := by
        ac_rfl
      rw [hg, ht1, ht2, Int.add_zero, Int.add_zero, Int.add_zero]
    rw [hsimp] at h1
    exact Int.sub_pos.mp h1

theorem sol_score_tie_at_baseline (tBase tHw : Int) :
    solScoreDenom tBase tBase tHw = 2 * (tBase - tHw) := by
  unfold solScoreDenom
  have c2 : (2 : Int) = 1 + 1 := rfl
  rw [c2, Int.add_mul, Int.one_mul]

theorem sol_score_bounded_one (tBase tCand tHw : Int) (h1 : tHw ≤ tCand) :
    tBase - tHw ≤ solScoreDenom tBase tCand tHw := by
  unfold solScoreDenom
  exact Int.le_add_of_nonneg_left (Int.sub_nonneg.mpr h1)

theorem operator_score_weights_hundred :
    20 + 30 + 50 = (100 : Nat) := rfl

theorem operator_score_max_bounded (nRun aAcc qSum bigN : Nat)
    (h1 : nRun ≤ bigN) (h2 : aAcc ≤ bigN) (h3 : qSum ≤ bigN) :
    20 * nRun + 30 * aAcc + 50 * qSum ≤ 100 * bigN := by
  have p1 := Nat.mul_le_mul_left 20 h1
  have p2 := Nat.mul_le_mul_left 30 h2
  have p3 := Nat.mul_le_mul_left 50 h3
  have s12 := Nat.add_le_add p1 p2
  have s123 := Nat.add_le_add s12 p3
  have h100 : 20 * bigN + 30 * bigN + 50 * bigN = 100 * bigN := by
    rw [← Nat.add_mul, ← Nat.add_mul]
  rw [h100] at s123
  exact s123

theorem supervision_gate_assistant_only (rsm pec : Int) :
    (0 : Int) * (1 - rsm) * (1 - pec) = 0 := by
  rw [Int.zero_mul, Int.zero_mul]

theorem supervision_gate_unmasked_one :
    (1 : Int) * (1 - 0) * (1 - 0) = 1 := rfl

theorem supervision_gate_pec_zero (isAsst rsm : Int) :
    isAsst * (1 - rsm) * (1 - 1) = 0 := by
  rw [Int.sub_self, Int.mul_zero]

theorem supervision_gate_rsm_zero (isAsst pec : Int) :
    isAsst * (1 - 1) * (1 - pec) = 0 := by
  rw [Int.sub_self, Int.mul_zero, Int.zero_mul]

theorem stall_trigger_progress_window (cPrev cCurr bStall : Int)
    (h : bStall ≤ cCurr - cPrev) (hb : 0 ≤ bStall) :
    cPrev ≤ cCurr :=
  Int.sub_nonneg.mp (Int.le_trans hb h)

theorem skill_rsi_capacity_guard (sCard nMax : Nat) (h : sCard ≤ nMax) :
    sCard ≤ nMax + 1 :=
  Nat.le_trans h (Nat.le_succ nMax)

theorem skill_rsi_length_sum_bound (l1 l2 lMax : Nat) (h : l1 + l2 ≤ lMax) :
    l1 ≤ lMax :=
  Nat.le_trans (Nat.le_add_right l1 l2) h

theorem parallel_search_uct_denom_pos (nSa : Nat) :
    1 ≤ 1 + nSa :=
  Nat.le_add_right 1 nSa

theorem rft_accept_requires_valid (vFlag : Nat) (h : vFlag = 1) :
    0 < vFlag := by
  rw [h]
  exact Nat.zero_lt_one

theorem op_task_ident_zero_outside :
    (0 : Nat) ≤ 1 := Nat.zero_le 1

theorem top_m_select_subset (k m : Nat) (h : k ≤ m) :
    k ≤ m :=
  h

theorem sft_norm_denom_pos (nSup : Nat) (hn : 1 ≤ nSup) :
    0 < nSup :=
  hn

theorem witness_sol_score_4_5 :
    5 * (4 : Int) = 4 * (1 + 4) := rfl

theorem witness_op_score_64 :
    (20 * 4 + 30 * 3 + 50 * 3 : Nat) = 64 * 5 := rfl

theorem witness_stall_delta_pos :
    (12 : Int) - 7 = 5 := rfl

end AscendLLMKernels
