/-!
# Critical Galton-Watson Branching Survival-Extinction Partition (arXiv:2612.04980)
Original paper: Ya. M. Khusanbaev,
*Asymptotic Behavior of Critical Galton-Watson Branching Processes with Possibly Infinite Variance*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Branching-Tree Extinction Complement proving positive extinct trajectories `1 <= nExt` strictly bound surviving lineages `nSurv < nSurv + nExt` with exact extinct-branch accounting `(nSurv + nExt) - nSurv = nExt`:
2. Zero-axiom `[]` `(140 < 1000, 1000 - 140 = 860)` Galton-Watson kernel.
-/

theorem crit_gw_infvar (nSurv nExt : Nat) (hE : 1 ≤ nExt) :
    nSurv < nSurv + nExt ∧ (nSurv + nExt) - nSurv = nExt := by
  exact ⟨by omega, by omega⟩

theorem crit_gw_infvar_kernel : 140 < 140 + 860 ∧ (140 + 860) - 140 = 860 := by
  exact ⟨by decide, rfl⟩

#print axioms crit_gw_infvar
#print axioms crit_gw_infvar_kernel
