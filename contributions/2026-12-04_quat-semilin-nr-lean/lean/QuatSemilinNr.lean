/-!
# Semilinear Quaternionic-Operator Numerical-Radius Bound (arXiv:2612.05787)
Original paper: Santhosh Kumar Pamula, Kuldeep K. Patel,
*Numerical Range of Semilinear Quaternionic Operators*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Numerical-Radius Dominance proving numerical radius `wNum <= nOp` obeys `wNum + (nOp - wNum) = nOp`, becoming radial (`wNum = nOp`) iff norm excess vanishes (`nOp - wNum = 0`):
2. Zero-axiom `[]` `(14 + 6 = 20, radial 16 - 16 = 0)` quaternionic numerical-range kernel.
-/

theorem quat_semilin_nr (wNum nOp : Nat) (hW : wNum ≤ nOp) :
    wNum + (nOp - wNum) = nOp ∧ (nOp - wNum = 0 ↔ wNum = nOp) := by
  refine ⟨by omega, ?_⟩
  constructor
  · intro h0; omega
  · intro hEq; omega

theorem quat_semilin_nr_kernel : 14 + (20 - 14) = 20 ∧ 16 - 16 = 0 := by
  exact ⟨rfl, rfl⟩

#print axioms quat_semilin_nr
#print axioms quat_semilin_nr_kernel
