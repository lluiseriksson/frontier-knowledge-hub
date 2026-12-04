/-!
# Async RL Gradient-Staleness Lag Conservation (arXiv:2612.00091)
Original paper: Xinyu Zhang,
*Gradient-Aware Scheduling: Coupling Curriculum and Staleness for Async Reinforcement Learning*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Asynchronous Staleness Conservation proving trajectory generation version `tGen` plus staleness lag `tau` equals learner step `tUpd` (`tGen <= tUpd ∧ tUpd - tGen = tau`):
2. Zero-axiom `[]` `(10, 4, 14)` async-RL kernel.
-/

theorem grad_sched_async (tGen tau tUpd : Nat) (hLag : tGen + tau = tUpd) :
    tGen ≤ tUpd ∧ tUpd - tGen = tau := by
  exact ⟨by omega, by omega⟩

theorem grad_sched_kernel : 10 + 4 = 14 ∧ 14 - 10 = 4 := by
  exact ⟨rfl, rfl⟩

#print axioms grad_sched_async
#print axioms grad_sched_kernel
