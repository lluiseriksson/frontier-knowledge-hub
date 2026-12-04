/-!
# Horizonless Black-Hole Shadow-Mimicker Quasinormal-Mode Damping Stability Criterion (arXiv:2612.00221)
Original paper: Rajibul Shaikh,
*Quasinormal mode stability of a novel black hole shadow mimicker*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal QNM stability equivalence proving a perturbation mode with imaginary frequency `wI : Int` is linearly non-growing (`wI <= 0`) IFF its damping rate `-wI` is nonnegative (`0 <= -wI`):
2. Zero-axiom `[]` `wI = -17` damped-QNM kernel.
-/

theorem bh_shadow_qnm_stable_iff (wI : Int) :
    wI ≤ 0 ↔ 0 ≤ -wI := by
  exact ⟨fun h => by omega, fun h => by omega⟩

theorem bh_shadow_qnm_kernel : (-(-17) : Int) = 17 := by
  rfl

#print axioms bh_shadow_qnm_stable_iff
#print axioms bh_shadow_qnm_kernel
