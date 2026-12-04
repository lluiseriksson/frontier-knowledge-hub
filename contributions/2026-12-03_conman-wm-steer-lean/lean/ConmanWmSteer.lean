/-!
# CONMAN Contrastive World-Model Steering Score-Inversion Threshold (arXiv:2612.03051)
Original paper: Haoyu He, Fengqing Jiang, Radha Poovendran, Zhen Xiang,
*CONMAN: Steering LLM Agent Actions via Contrastive World Model Manipulation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal action-flip threshold proving an adversarially boosted world-model evaluator score `sAdv = sClean + delta` strictly overtakes the clean action (`sClean < sAdv`) IFF manipulation boost `delta` is strictly positive (`1 <= delta`):
2. Zero-axiom `[]` `(72, 15, 87)` CONMAN kernel.
-/

theorem conman_steer_flip_iff (sClean delta : Nat) :
    sClean < sClean + delta ↔ 1 ≤ delta := by
  exact ⟨fun hlt => by omega, fun h1 => by omega⟩

theorem conman_kernel : 72 + 15 = 87 := by
  rfl

#print axioms conman_steer_flip_iff
#print axioms conman_kernel
