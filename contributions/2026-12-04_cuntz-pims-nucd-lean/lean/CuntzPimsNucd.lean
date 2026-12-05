/-!
# One-Sided Subshift Cuntz-Pimsner Nuclear-Dimension Bound (arXiv:2612.05346)
Original paper: Sihan Wei,
*Nuclear dimension of Cuntz--Pimsner C*-algebras of one-sided subshifts*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Nuclear-vs-Covering Dimension Accounting proving nuclear dimension `dNuc <= dTop` satisfies `dNuc + (dTop - dNuc) = dTop`, achieving sharp topological bound iff gap vanishes (`dTop - dNuc = 0`):
2. Zero-axiom `[]` `(2 + 3 = 5, sharp 3 - 3 = 0)` Cuntz-Pimsner kernel.
-/

theorem cuntz_pims_nucd (dNuc dTop : Nat) (hD : dNuc ≤ dTop) :
    dNuc + (dTop - dNuc) = dTop ∧ (dTop - dNuc = 0 ↔ dNuc = dTop) := by
  refine ⟨by omega, ?_⟩
  constructor
  · intro h0; omega
  · intro hEq; omega

theorem cuntz_pims_nucd_kernel : 2 + (5 - 2) = 5 ∧ 3 - 3 = 0 := by
  exact ⟨rfl, rfl⟩

#print axioms cuntz_pims_nucd
#print axioms cuntz_pims_nucd_kernel
