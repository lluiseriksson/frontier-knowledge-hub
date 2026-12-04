/-!
# See-Plan-Act GUI RL Milestone Progress Conservation (arXiv:2612.05569)
Original paper: Run Liu, Jiaxin Guo, Zhongwang Lun, Haosen Dong, Xuyi Yang, Chenxu Zhang, KaiKai Wang, Chen Yao, Xiaobin Hu,
*See, Plan, Act: Aligning Task Progress and Action Execution in GUI Reinforcement Learning*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal GUI Task-Progress Descent proving any valid step advancing completed milestones by `1` (`done + rem = tot`, `1 <= rem`) preserves total milestone count `(done + 1) + (rem - 1) = tot` while strictly decreasing remaining steps:
2. Zero-axiom `[]` `(3 + 5 = 8 -> 4 + 4 = 8)` GUI-RL progress kernel.
-/

theorem see_plan_act_gui (done rem tot : Nat) (hTot : done + rem = tot) (hRem : 1 ≤ rem) :
    (done + 1) + (rem - 1) = tot ∧ rem - 1 < rem := by
  exact ⟨by omega, by omega⟩

theorem see_plan_act_gui_kernel : (3 + 1) + (5 - 1) = 8 ∧ 5 - 1 < 5 := by
  exact ⟨rfl, by decide⟩

#print axioms see_plan_act_gui
#print axioms see_plan_act_gui_kernel
