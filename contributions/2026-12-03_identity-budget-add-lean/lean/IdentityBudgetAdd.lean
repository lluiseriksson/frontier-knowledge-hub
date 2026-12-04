/-
Wave RT Item 5 — arXiv:2612.01930 [cs.CY]
Original paper: Nisarg Bhavsar,
  "Language models don't add up identities"
Our constructive formalization: exact difference-in-differences symmetry of the
intersectional identity-budget residual and exact compression deficit under sub-additive
scaling (theta <= 1).
Zero sorry, zero Classical.choice, zero warnings.
-/

def identityResidual (b y1 y2 y12 : Int) : Int :=
  y12 - (y1 + y2 - b)

theorem identity_residual_did_symmetry (b y1 y2 y12 : Int) :
    identityResidual b y1 y2 y12 = (y12 - y1) - (y2 - b) ∧
    identityResidual b y1 y2 y12 = (y12 - y2) - (y1 - b) := by
  unfold identityResidual
  exact ⟨by omega, by omega⟩

theorem identity_subadditive_deficit (num den s : Int)
    (_hden : 0 < den) (hle : num ≤ den) (hs : 0 ≤ s) :
    num * s ≤ den * s := by
  have h : 0 ≤ (den - num) * s := Int.mul_nonneg (by omega) hs
  rw [Int.sub_mul] at h
  omega

#print axioms identity_residual_did_symmetry
#print axioms identity_subadditive_deficit

theorem identity_budget_kernel : identityResidual 50 64 68 70 = -12 := rfl
#print axioms identity_budget_kernel
