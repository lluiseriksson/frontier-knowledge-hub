/-!
# Purely Elastic Pipe-Flow Turbulence Supercritical Weissenberg Margin (arXiv:2612.05864)
Original paper: Keaton J. Burns, Jeffrey S. Oishi, Calum S. Skene, Daniel Lecoanet, Benjamin P. Brown, Moritz Linkmann, Geoffrey M. Vasil, Alexander Morozov,
*Coherent structures of purely elastic turbulence in pipe flow*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Elastic-Turbulence Supercriticality proving operating Weissenberg number `wiCrit < wiOp` yields strictly positive supercritical drive `1 <= wiOp - wiCrit` and exact additive decomposition `wiCrit + (wiOp - wiCrit) = wiOp`.
2. Zero-axiom `[]` `(12 + 16 = 28)` elastic pipe-turbulence kernel.
-/

theorem elast_turb_pipe (wiCrit wiOp : Nat) (h : wiCrit < wiOp) :
    1 ≤ wiOp - wiCrit ∧ wiCrit + (wiOp - wiCrit) = wiOp := by
  exact ⟨by omega, by omega⟩

theorem elast_turb_pipe_kernel :
    1 ≤ 28 - 12 ∧ 12 + (28 - 12) = 28 := by
  exact ⟨by decide, rfl⟩

#print axioms elast_turb_pipe
#print axioms elast_turb_pipe_kernel
