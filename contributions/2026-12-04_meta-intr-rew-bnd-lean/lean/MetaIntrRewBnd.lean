/-!
# Meta-Learned Intrinsic-Reward Dominance Over Extrinsic Signal (arXiv:2612.00694)
Original paper: Dilith Jayakody, Domenic Rosati, Janarthanan Rajendran,
*Instability of Meta-Learning Intrinsic Rewards for Policy Gradient Reinforcement Learning*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal intrinsic-domination bound proving whenever runaway meta-learned intrinsic reward exceeds true extrinsic task reward (`rExt < rInt`), extrinsic reward accounts for strictly less than half of shaped total (`2 * rExt < rExt + rInt`):
2. Zero-axiom `[]` `(10, 45)` intrinsic-reward kernel.
-/

theorem meta_intr_dom (rExt rInt : Nat) (h : rExt < rInt) :
    2 * rExt < rExt + rInt := by
  omega

theorem meta_intr_kernel : 2 * 10 = 20 ∧ 10 + 45 = 55 := by
  exact ⟨rfl, rfl⟩

#print axioms meta_intr_dom
#print axioms meta_intr_kernel
