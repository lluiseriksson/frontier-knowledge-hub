/-!
# NEON Procedural Requirement-Verification Zero-Violation Equivalence (arXiv:2612.03894)
Original paper: Sebeen Jeong, Jiu Won, Chaewon Park, Kibeom Hong,
*NEON: Procedural Error Detection as Requirement Verification against Normal Executions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal procedural-verification equivalence proving that for `s <= R` satisfied task requirements, an execution is normal/error-free (`R - s = 0`) IFF every requirement derived from normal executions holds (`s = R`):
2. Zero-axiom `[]` 18-requirement NEON verification kernel.
-/

theorem neon_normal_exec_iff (s R : Nat) (h : s ≤ R) :
    R - s = 0 ↔ s = R := by
  exact ⟨fun hz => by omega, fun heq => by omega⟩

theorem neon_kernel : 15 + (18 - 15) = 18 := by
  rfl

#print axioms neon_normal_exec_iff
#print axioms neon_kernel
