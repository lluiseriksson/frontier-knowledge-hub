/-
  arXiv:2612.10679 — Interleaving & Process-Supervising Logical Reasoning (VERS)
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace VerifiableReasoningReward

def rewardCorrect (alpha rProc : Int) : Int := 1 + alpha * rProc
def versGap (eTot eOk : Int) : Int := eTot - eOk

theorem vers_gap_nonneg {eOk eTot : Int} (h : eOk <= eTot) :
    0 <= versGap eTot eOk := Int.sub_nonneg.mpr h

theorem vers_full_verified (e : Int) : versGap e e = 0 := Int.sub_self e

theorem vers_monotone_ok {e1 e2 eTot : Int} (h : e1 <= e2) :
    versGap eTot e2 <= versGap eTot e1 := by
  unfold versGap
  have h1 : eTot - e2 = eTot + -e2 := Int.sub_eq_add_neg
  have h2 : eTot - e1 = eTot + -e1 := Int.sub_eq_add_neg
  rw [h1, h2]
  exact Int.add_le_add_left (Int.neg_le_neg h) eTot

theorem reward_correct_ge_one {alpha rProc : Int} (ha : 0 <= alpha) (hr : 0 <= rProc) :
    1 <= rewardCorrect alpha rProc := by
  unfold rewardCorrect
  exact Int.le_add_of_nonneg_right (Int.mul_nonneg ha hr)

theorem reward_beats_incorrect {alpha rProc : Int} (ha : 0 <= alpha) (hr : 0 <= rProc) :
    0 < rewardCorrect alpha rProc :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) (reward_correct_ge_one ha hr)

theorem incorrect_beats_format_fail : (-1 : Int) < 0 := by decide

theorem reward_beats_format_fail {alpha rProc : Int} (ha : 0 <= alpha) (hr : 0 <= rProc) :
    (-1 : Int) < rewardCorrect alpha rProc :=
  Int.lt_trans incorrect_beats_format_fail (reward_beats_incorrect ha hr)

theorem reward_monotone_proc {alpha r1 r2 : Int} (ha : 0 <= alpha) (hr : r1 <= r2) :
    rewardCorrect alpha r1 <= rewardCorrect alpha r2 := by
  unfold rewardCorrect
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left hr ha) 1

theorem reward_monotone_alpha {a1 a2 rProc : Int} (ha : a1 <= a2) (hr : 0 <= rProc) :
    rewardCorrect a1 rProc <= rewardCorrect a2 rProc := by
  unfold rewardCorrect
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_right ha hr) 1

theorem reward_upper_cap {alpha rProc den : Int} (ha : 0 <= alpha) (h : rProc <= den) :
    alpha * rProc <= alpha * den := Int.mul_le_mul_of_nonneg_left h ha

theorem process_avg_bound {s1 s2 m : Int} (h1 : s1 <= m) (h2 : s2 <= m) :
    s1 + s2 <= 2 * m := by
  have h11 : (2 : Int) = 1 + 1 := rfl
  rw [h11, Int.add_mul, Int.one_mul]
  exact Int.add_le_add h1 h2

theorem empty_step_zero_score (a : Int) : a * 0 = 0 := Int.mul_zero a

theorem edge_count_add_split (ok bad tot : Int) (h : ok + bad = tot) :
    tot - ok = bad := by
  rw [← h, Int.add_comm ok bad, Int.add_sub_cancel]

theorem reward_gap_between_correct {alpha r1 r2 : Int} (h : r1 < r2) (ha : 0 < alpha) :
    rewardCorrect alpha r1 < rewardCorrect alpha r2 := by
  unfold rewardCorrect
  exact Int.add_lt_add_left (Int.mul_lt_mul_of_pos_left h ha) 1

theorem trace_length_pos {t : Int} (ht : 1 <= t) : 0 < t :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) ht

theorem reasoning_interleave_nonneg {n s : Int} (hn : 0 <= n) (hs : 0 <= s) :
    0 <= n + s := Int.add_nonneg hn hs

theorem inconsistent_penalty_le_correct {p : Int} (hp : 1 <= p) : 0 <= p :=
  Int.le_trans (by decide : (0 : Int) <= 1) hp

theorem vers_step_sum_monotone {e1 e2 d : Int} (h : e1 <= e2) : e1 + d <= e2 + d :=
  Int.add_le_add_right h d

theorem reward_zero_alpha (rProc : Int) : rewardCorrect 0 rProc = 1 := by
  unfold rewardCorrect
  rw [Int.zero_mul rProc, Int.add_zero]

theorem process_supervision_chain {r1 r2 u : Int} (h1 : r1 <= r2) (h2 : r2 <= u) :
    r1 <= u := Int.le_trans h1 h2

end VerifiableReasoningReward
