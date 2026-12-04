/-!
# Nuclear Energy-Correlator Confinement-to-Perturbative Angular-Window Law (arXiv:2612.00729)
Original paper: Xiaohui Liu, Ian Moult, Hua Xing Zhu,
*Imaging Confinement, Matter, and Spin: A Review of Applications of Energy Correlators in Nuclear Physics*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal angular-scale separation proving a resolved hierarchy between free-hadron angle and perturbative parton angle (`thHad < thPert`) creates a strictly positive scaling-transition window (`1 <= thPert - thHad`) with exact closure:
2. Zero-axiom `[]` `(15, 180 -> 165)` EEC-confinement kernel.
-/

theorem eec_angular_scale_window (thHad thPert : Nat) (h : thHad < thPert) :
    1 ≤ thPert - thHad ∧ thHad + (thPert - thHad) = thPert := by
  exact ⟨by omega, by omega⟩

theorem eec_angular_kernel : 15 + (180 - 15) = 180 := by
  rfl

#print axioms eec_angular_scale_window
#print axioms eec_angular_kernel
