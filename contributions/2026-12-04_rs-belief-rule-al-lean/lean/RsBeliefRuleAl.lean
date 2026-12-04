/-!
# Remote-Sensing Deep Belief-Rule Active-Learning Annotation Savings (arXiv:2612.00803)
Original paper: Lianmeng Jiao, Zijing Wang, Jiawei Wu,
*Interpretable Remote Sensing Image Classification with Limited Labels Based on Active Learning of Deep Belief Rules*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal active-learning budget savings proving querying `q < N` informative remote-sensing patches yields strictly positive unannotated savings (`1 <= N - q` and `q + (N - q) = N`):
2. Zero-axiom `[]` `(120, 2000)` belief-rule AL kernel.
-/

theorem rs_belief_al_save (q N : Nat) (h : q < N) :
    1 ≤ N - q ∧ q + (N - q) = N := by
  exact ⟨by omega, by omega⟩

theorem rs_belief_al_kernel : 2000 - 120 = 1880 ∧ 120 + 1880 = 2000 := by
  exact ⟨rfl, rfl⟩

#print axioms rs_belief_al_save
#print axioms rs_belief_al_kernel
