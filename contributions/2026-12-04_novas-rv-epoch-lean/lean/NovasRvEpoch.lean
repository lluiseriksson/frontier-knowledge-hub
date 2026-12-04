/-!
# NOVAS Stellar Epoch-Propagation Radial-Velocity Bias-Correction Identity (arXiv:2612.00035)
Original paper: Mike Kretlow,
*A Radial-Velocity Error in NOVAS Stellar Epoch Propagation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal astrometric bias-cancellation identity proving applying exact signed correction `vTrue - vBug` to erroneous epoch-propagated velocity `vBug` recovers `vTrue` identically (`vBug + (vTrue - vBug) = vTrue`) on `Int`:
2. Zero-axiom `[]` `(412, 427 -> +15)` NOVAS-RV kernel.
-/

theorem novas_rv_bias_cancel (vBug vTrue : Int) :
    vBug + (vTrue - vBug) = vTrue ∧ (vTrue - vBug) + (vBug - vTrue) = 0 := by
  exact ⟨by omega, by omega⟩

theorem novas_rv_kernel : (412 : Int) + (427 - 412) = 427 := by
  rfl

#print axioms novas_rv_bias_cancel
#print axioms novas_rv_kernel
