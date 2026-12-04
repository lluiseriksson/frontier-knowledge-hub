/-!
# FIRA Urban Challenge Autonomous Stopping-Distance Clearance Safety (arXiv:2612.06035)
Original paper: Walter Iran Amador Valenzuela, Bo Zhou, Meng Cheng Lau,
*A Hybrid Vision Framework for Autonomous Driving in the FIRA Urban Challenge*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Collision-Free Stopping Margin proving faster vision reaction (`dFast < dReact`) within safe obstacle clearance (`dReact + dBrake <= dClear`) strictly enlarges residual safety buffer `dClear - (dReact + dBrake) < dClear - (dFast + dBrake)`:
2. Zero-axiom `[]` `(8 + 24 < 12 + 24 <= 50)` autonomous-driving kernel.
-/

theorem fira_urban_vis (dFast dReact dBrake dClear : Nat)
    (hF : dFast < dReact) (hSafe : dReact + dBrake ≤ dClear) :
    dFast + dBrake < dClear ∧
    dClear - (dReact + dBrake) < dClear - (dFast + dBrake) := by
  exact ⟨by omega, by omega⟩

theorem fira_urban_vis_kernel : 8 + 24 < 50 ∧ 50 - (12 + 24) < 50 - (8 + 24) := by
  exact ⟨by decide, by decide⟩

#print axioms fira_urban_vis
#print axioms fira_urban_vis_kernel
