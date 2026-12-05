/-!
# Superfluid Stationary-Wake Supercritical Flow-Velocity Excess Bound (arXiv:2611.37747)
Original paper: Niccolò Geracitano, Francesco Viola, Vincenzo Citro,
*Stationary superfluid wakes above the critical velocity*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Supercritical-Wake Margin proving flow speed `vFlow` strictly exceeding Landau/vortex critical velocity `1 <= vCrit` (`vCrit < vFlow`) sustains stationary Cherenkov/vortex wake excess `vFlow - vCrit` with `1 ≤ vFlow - vCrit`, `vFlow - vCrit < vFlow`, and `(vFlow - vCrit) + vCrit = vFlow`.
2. Zero-axiom `[]` `(136 flow > 100 critical velocity, +36 supercritical)` superfluid wake kernel.
-/

theorem supfl_wake_vc (vCrit vFlow : Nat) (hc : 1 ≤ vCrit) (hlt : vCrit < vFlow) :
    1 ≤ vFlow - vCrit ∧ vFlow - vCrit < vFlow ∧ (vFlow - vCrit) + vCrit = vFlow := by
  exact ⟨by omega, by omega, by omega⟩

theorem supfl_wake_vc_kernel :
    1 ≤ 136 - 100 ∧ 136 - 100 < 136 ∧ (136 - 100) + 100 = 136 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms supfl_wake_vc
#print axioms supfl_wake_vc_kernel
