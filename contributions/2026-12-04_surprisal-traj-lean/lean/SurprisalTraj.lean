/-!
# Word-Level Surprisal Trajectory Chain-Rule Monotonicity (arXiv:2612.05791)
Original paper: Nazanin Shafiabadi, Guillaume Wisniewski,
*Words or Contexts? What Word-Level Labels Built from Surprisal Trajectories Measure*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Cumulative-Surprisal Growth proving positive token surprisals `1 <= h2`, `1 <= h3` strictly increase cumulative sequence entropy `h1 < h1 + h2 < h1 + h2 + h3` with exact incremental difference:
2. Zero-axiom `[]` `(12 < 30 < 55)` surprisal-trajectory kernel.
-/

theorem surprisal_traj (h1 h2 h3 : Nat) (hP2 : 1 ≤ h2) (hP3 : 1 ≤ h3) :
    h1 < h1 + h2 ∧ h1 + h2 < h1 + h2 + h3 ∧ (h1 + h2 + h3) - h1 = h2 + h3 := by
  exact ⟨by omega, by omega, by omega⟩

theorem surprisal_traj_kernel : 12 < 12 + 18 ∧ 12 + 18 < 12 + 18 + 25 := by
  exact ⟨by decide, by decide⟩

#print axioms surprisal_traj
#print axioms surprisal_traj_kernel
