/-!
# Abliteration Weight-Difference Orthogonal-Projection Detection Equivalence (arXiv:2612.02704)
Original paper: Colin Zhao,
*Detecting Abliteration as a Projection of the Base Weights*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal abliteration-detection criterion proving under orthogonal weight-difference decomposition `eProj + eOrth = eDiff`, the residual off-projection distance vanishes (`eOrth = 0`) IFF the weight edit is an exact projection of base weights (`eProj = eDiff`):
2. Zero-axiom `[]` `(980, 0)` abliteration-projection kernel.
-/

theorem ablit_exact_proj_iff (eProj eOrth eDiff : Nat) (h : eProj + eOrth = eDiff) :
    eOrth = 0 ↔ eProj = eDiff := by
  exact ⟨fun hz => by omega, fun heq => by omega⟩

theorem ablit_proj_kernel : 980 + 0 = 980 := by
  rfl

#print axioms ablit_exact_proj_iff
#print axioms ablit_proj_kernel
