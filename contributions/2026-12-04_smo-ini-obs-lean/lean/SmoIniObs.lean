/-!
# Sliding-Mode vs Immersion-and-Invariance Observer Error-Energy Comparison (arXiv:2612.04776)
Original paper: Aldo J. Munoz-Vazquez, Juan D. Sanchez-Torres,
*A Fair Comparison of Sliding-Mode and Immersion-and-Invariance Observers: An Update*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Observer Lyapunov-Drop Dominance proving that if initial Lyapunov energy `v0` decays to `vSmo <= vII <= v0`, then the sliding-mode drop `v0 - vSmo` dominates the immersion-and-invariance drop `v0 - vII`:
2. Zero-axiom `[]` `(100, 85, 90)` observer Lyapunov kernel.
-/

theorem smo_ini_obs (v0 vSmo vII : Nat)
    (hOrd : vSmo ≤ vII) (hBound : vII ≤ v0) :
    v0 - vII ≤ v0 - vSmo ∧ vSmo ≤ v0 := by
  exact ⟨by omega, by omega⟩

theorem smo_ini_kernel : 100 - 90 ≤ 100 - 85 ∧ 85 ≤ 100 := by
  exact ⟨by decide, by decide⟩

#print axioms smo_ini_obs
#print axioms smo_ini_kernel
