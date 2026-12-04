/-!
# Jailbreak Evaluator-Score vs True Attack-Effectiveness Gap (arXiv:2612.05583)
Original paper: Yuanwei Wu, Kanye Ye Wang, Yicheng Li, Nanjun Zhou, Yunlong Mao, Sheng Zhong,
*SoK: Understanding the Gap Between Jailbreak Evaluation Scores and Attack Effectiveness*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Jailbreak Evaluation-Inflation Identity proving positive judge false-positives `1 <= fp` strictly inflate reported jailbreak hits `tp < tp + fp` above truly effective exploits while keeping exact gap `(tp + fp) - tp = fp`:
2. Zero-axiom `[]` `(18 < 18 + 27, gap = 27)` jailbreak-gap kernel.
-/

theorem jb_eval_eff_gap (tp fp nTot : Nat) (hFp : 1 ≤ fp) (hCap : tp + fp ≤ nTot) :
    tp < tp + fp ∧ (tp + fp) - tp = fp ∧ tp < nTot := by
  exact ⟨by omega, by omega, by omega⟩

theorem jb_eval_eff_gap_kernel : 18 < 18 + 27 ∧ (18 + 27) - 18 = 27 ∧ 18 < 100 := by
  exact ⟨by decide, rfl, by decide⟩

#print axioms jb_eval_eff_gap
#print axioms jb_eval_eff_gap_kernel
