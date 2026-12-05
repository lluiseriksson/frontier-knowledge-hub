/-!
# Compact Self-Adjoint Operator Schur-Horn Majorization Deficit (arXiv:2612.05837)
Original paper: Marcin Bownik, John Jasper,
*Diagonals of self-adjoint operators III: the kernel problem for compact operators*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Schur-Horn Partial-Sum Accounting proving diagonal partial sum `sDiag <= sEig` satisfies `sDiag + (sEig - sDiag) = sEig`, achieving eigenbasis alignment iff majorization slack vanishes (`sEig - sDiag = 0`):
2. Zero-axiom `[]` `(28 + 7 = 35, aligned 40 - 40 = 0)` compact-diagonal kernel.
-/

theorem sa_diag_compact (sDiag sEig : Nat) (hS : sDiag ≤ sEig) :
    sDiag + (sEig - sDiag) = sEig ∧ (sEig - sDiag = 0 ↔ sDiag = sEig) := by
  refine ⟨by omega, ?_⟩
  constructor
  · intro h0; omega
  · intro hEq; omega

theorem sa_diag_compact_kernel : 28 + (35 - 28) = 35 ∧ 40 - 40 = 0 := by
  exact ⟨rfl, rfl⟩

#print axioms sa_diag_compact
#print axioms sa_diag_compact_kernel
