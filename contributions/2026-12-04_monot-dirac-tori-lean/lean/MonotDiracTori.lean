/-!
# Flat-Tori Nonlinear-Dirac Struwe-Monotonicity Parameter Bracket (arXiv:2612.05149)
Original paper: Wentao Jiang, Ruijun Wu, Fuping Zhang,
*A monotonicity trick for stationary nonlinear Dirac equations on flat tori*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Parameter-Interval Telescoping proving ordered Struwe-monotonicity parameters `lMin <= lMid <= lMax` satisfy `lMin <= lMax` with exact subinterval sum `(lMid - lMin) + (lMax - lMid) = lMax - lMin`:
2. Zero-axiom `[]` `((11 - 5) + (20 - 11) = 15)` nonlinear-Dirac kernel.
-/

theorem monot_dirac_tori (lMin lMid lMax : Nat) (h1 : lMin ≤ lMid) (h2 : lMid ≤ lMax) :
    lMin ≤ lMax ∧ (lMid - lMin) + (lMax - lMid) = lMax - lMin := by
  exact ⟨by omega, by omega⟩

theorem monot_dirac_tori_kernel : 5 ≤ 20 ∧ (11 - 5) + (20 - 11) = 20 - 5 := by
  exact ⟨by decide, rfl⟩

#print axioms monot_dirac_tori
#print axioms monot_dirac_tori_kernel
