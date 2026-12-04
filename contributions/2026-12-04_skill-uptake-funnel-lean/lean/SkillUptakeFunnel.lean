/-!
# LLM-Agent Skill Availability-Uptake-Conversion Funnel Bound (arXiv:2612.01715)
Original paper: Penghao Jiang, Jiayi Li, Jiaojiao Jiang, Yulei Sui, Xiao Cheng,
*From Availability to Utility: Auditing Skill Uptake and Conversion in LLM Agents*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal skill-conversion funnel bound proving whenever successful conversions do not exceed invoked skills (`nConv <= nUp`) and invoked skills do not exceed available skills (`nUp <= nAvail`), drop-offs across both funnel stages sum exactly to total unrealized availability (`(nAvail - nUp) + (nUp - nConv) = nAvail - nConv`):
2. Zero-axiom `[]` `(50, 32, 21)` skill-funnel kernel.
-/

theorem skill_funnel_dropoff (nAvail nUp nConv : Nat) (h1 : nConv ≤ nUp) (h2 : nUp ≤ nAvail) :
    (nAvail - nUp) + (nUp - nConv) = nAvail - nConv := by
  omega

theorem skill_funnel_kernel : (50 - 32) + (32 - 21) = 29 ∧ 50 - 21 = 29 := by
  exact ⟨rfl, rfl⟩

#print axioms skill_funnel_dropoff
#print axioms skill_funnel_kernel
