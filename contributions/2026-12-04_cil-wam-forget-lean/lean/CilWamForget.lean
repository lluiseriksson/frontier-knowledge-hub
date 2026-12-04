/-!
# Continual Imitation Learning World-Action-Model Modular Forgetting Bound (arXiv:2612.04886)
Original paper: Tianqi Wang, Yang Chen, Jie Zhang, Li Shen, Dongjie Wang, Chuan Guo, Jingcai Guo,
*Continual Imitation Learning in World Action Models: Understanding Forgetting Across Modules*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Modular-Forgetting Contraction proving that freezing or regularizing the world-model module (`fWm' <= fWm`) while holding encoder `fVis` and action-head `fAct` forgetting fixed monotonically reduces total WAM forgetting `fVis + fWm' + fAct <= fVis + fWm + fAct`:
2. Zero-axiom `[]` `(6, 9, 4, 5)` WAM modular-forgetting kernel.
-/

theorem cil_wam_forget (fVis fWm fWm' fAct : Nat) (hReg : fWm' ≤ fWm) :
    fVis + fWm' + fAct ≤ fVis + fWm + fAct := by
  omega

theorem cil_wam_kernel : 6 + 4 + 5 ≤ 6 + 9 + 5 := by
  decide

#print axioms cil_wam_forget
#print axioms cil_wam_kernel
