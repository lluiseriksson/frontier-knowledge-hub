/-!
# Coding-Agent Leaderboard Model-Specific Harness Interaction Decomposition (arXiv:2612.00693)
Original paper: Yuanyuan Tan, Yingxin Jia, Youwen Zhu, Weijia Han, Shijin Wang, Jinming He,
*Can Coding-Agent Leaderboards Tell Whether a Harness Advantage Is Model-Specific? An Audit of Terminal-Bench and SWE-bench*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 2x2 factorial DiD symmetry proving harness-gain difference across models equals model-gain difference across harnesses (`(a2 - a1) - (b2 - b1) = (a2 - b2) - (a1 - b1)`):
2. Zero-axiom `[]` `(60, 75, 62, 65)` leaderboard-audit kernel.
-/

theorem harness_model_did_symm (a1 a2 b1 b2 : Int) :
    (a2 - a1) - (b2 - b1) = (a2 - b2) - (a1 - b1) := by
  omega

theorem harness_model_kernel : ((75 : Int) - 60) - (65 - 62) = 12 ∧ ((75 : Int) - 65) - (60 - 62) = 12 := by
  exact ⟨rfl, rfl⟩

#print axioms harness_model_did_symm
#print axioms harness_model_kernel
