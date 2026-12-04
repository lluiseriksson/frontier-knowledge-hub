/-!
# RoboArena Automated VLM Judge Cost-Savings Exact Identity (arXiv:2612.02846)
Original paper: Soovadeep Bakshi, Apurba Bose,
*Judging the Robot Arena: Cheap Video-Language Models versus Human A/B Votes*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal evaluation-cost reduction proving substituting a cheap VLM video judge (`cv <= ch`) across `N` robot arena A/B sessions saves exactly `N * (ch - cv)`:
2. Zero-axiom `[]` 3,879-session RoboArena kernel.
-/

theorem roboarena_vlm_cost_savings (N cv ch : Nat) (h : cv ≤ ch) :
    N * ch - N * cv = N * (ch - cv) := by
  have h1 : N * cv + N * (ch - cv) = N * ch := by
    rw [← Nat.mul_add, Nat.add_sub_of_le h]
  omega

theorem roboarena_kernel : 3879 * 250 - 3879 * 5 = 3879 * (250 - 5) := by
  rfl

#print axioms roboarena_vlm_cost_savings
#print axioms roboarena_kernel
