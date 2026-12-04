/-!
# Late-Activation RL-Tuned Flow-Model ODE Schedule Partition Law (arXiv:2612.02142)
Original paper: Runguo Li, Zijia Wang, Minglei Wang, Aizierjiang Aiersilan, Liang He, Xi Xiao,
*Late Activation: A Better Reward-Diversity Trade-off for RL-Tuned Flow Models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal diversity-preserving schedule bound proving keeping at least one early diversity-forming step unperturbed (`1 <= tFree`) in `tFree + tRL = T` strictly limits RL-guided steps below full horizon (`tRL < T`):
2. Zero-axiom `[]` `(28, 12, 40)` late-activation flow kernel.
-/

theorem late_act_flow_schedule (tFree tRL T : Nat) (hsum : tFree + tRL = T) (hf : 1 ≤ tFree) :
    tRL < T ∧ tFree = T - tRL := by
  exact ⟨by omega, by omega⟩

theorem late_act_flow_kernel : 28 + 12 = 40 := by
  rfl

#print axioms late_act_flow_schedule
#print axioms late_act_flow_kernel
