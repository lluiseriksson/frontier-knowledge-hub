/-!
# Retail Merchandise-Planning RL Open-to-Buy Budget Conservation (arXiv:2612.00913)
Original paper: Ankur Verma, Namrata Gupta, Siddharth Shahi, Ankit Raj, Vasu Bhanderi, Vishnu Bhanderi,
*Retail Merchandise Planning using Reinforcement Learning*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal open-to-buy conservation proving shifting `d <= bRes` merchandise budget from seasonal reserve into active SKU buys preserves total retail budget (`(bAct + d) + (bRes - d) = bAct + bRes`):
2. Zero-axiom `[]` `(720, 280, 80)` merchandise-RL kernel.
-/

theorem retail_otb_cons (bAct bRes d : Nat) (h : d ≤ bRes) :
    (bAct + d) + (bRes - d) = bAct + bRes := by
  omega

theorem retail_otb_kernel : (720 + 80) + (280 - 80) = 1000 ∧ 720 + 280 = 1000 := by
  exact ⟨rfl, rfl⟩

#print axioms retail_otb_cons
#print axioms retail_otb_kernel
