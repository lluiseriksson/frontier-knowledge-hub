/-
Wave RU Item 5 — arXiv:2612.01649 [cs.IR]
Original paper: Ruifeng Ren, Shaojie Zhu, Yudong Li, Jingsen Zhang, Yong Liu, Chengxiang Zhuo,
  "Aligning Where It Matters: Critical-Branch Preference Optimization for LLM-based Generative Recommendation"
Our constructive formalization: exact prefix log-probability cancellation in hierarchical
Semantic ID (SID) preference optimization, proving invariance of the preference margin to
shared-prefix shifts and 100% localization to the critical diverging suffix.
Zero sorry, zero Classical.choice, zero warnings.
-/

def sumInt : List Int → Int
  | [] => 0
  | x :: xs => x + sumInt xs

theorem sumInt_append (xs ys : List Int) :
    sumInt (xs ++ ys) = sumInt xs + sumInt ys := by
  induction xs with
  | nil => simp [sumInt]
  | cons x rest ih =>
    simp only [List.cons_append, sumInt, ih]
    omega

theorem sid_shared_prefix_cancellation (pref sufPos sufNeg : List Int) :
    sumInt (pref ++ sufPos) - sumInt (pref ++ sufNeg) = sumInt sufPos - sumInt sufNeg := by
  rw [sumInt_append, sumInt_append]
  omega

theorem sid_prefix_shift_invariance (pref1 pref2 sufPos sufNeg : List Int) :
    sumInt (pref1 ++ sufPos) - sumInt (pref1 ++ sufNeg) =
    sumInt (pref2 ++ sufPos) - sumInt (pref2 ++ sufNeg) := by
  rw [sid_shared_prefix_cancellation, sid_shared_prefix_cancellation]

#print axioms sid_shared_prefix_cancellation
#print axioms sid_prefix_shift_invariance

theorem sid_critical_branch_kernel : sumInt ([-12, -8] ++ [-3, -2]) - sumInt ([-12, -8] ++ [-9, -7]) = 11 := rfl
#print axioms sid_critical_branch_kernel
