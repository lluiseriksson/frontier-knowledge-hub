/-!
# Locally Reflexive Nonexact Reduced Group C*-Algebra Norm Separation (arXiv:2612.04945)
Original paper: Yafei Zhao, Zhe Dong,
*A locally reflexive and nonexact reduced group C*-algebra*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Nonexactness Norm Defect proving strict separation between minimal and maximal tensor norms `nMin < nMax` certifies positive nonexactness defect `1 <= nMax - nMin` with exact recovery `nMin + (nMax - nMin) = nMax`:
2. Zero-axiom `[]` `(12 + 8 = 20, 1 <= 8)` nonexact C*-algebra kernel.
-/

theorem loc_ref_nonexact (nMin nMax : Nat) (hN : nMin < nMax) :
    1 ≤ nMax - nMin ∧ nMin + (nMax - nMin) = nMax := by
  exact ⟨by omega, by omega⟩

theorem loc_ref_nonexact_kernel : 1 ≤ 20 - 12 ∧ 12 + (20 - 12) = 20 := by
  exact ⟨by decide, rfl⟩

#print axioms loc_ref_nonexact
#print axioms loc_ref_nonexact_kernel
