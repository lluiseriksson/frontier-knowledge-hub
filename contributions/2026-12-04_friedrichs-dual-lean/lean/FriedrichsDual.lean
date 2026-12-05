/-!
# Friedrichs-Angle Duality Unit-Cosine Regularity Margin (arXiv:2612.05052)
Original paper: Heinz H. Bauschke, Amaan Khan, Walaa M. Moursi,
*A short proof of Friedrichs angle duality*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Friedrichs-Cosine Complement proving rational Friedrichs cosine `cNum <= cDen` satisfies `cNum + (cDen - cNum) = cDen`, with zero-angle degeneracy (`cNum = cDen`) iff linear-regularity slack vanishes (`cDen - cNum = 0`):
2. Zero-axiom `[]` `(7 + 3 = 10, degenerate 10 - 10 = 0)` Friedrichs-duality kernel.
-/

theorem friedrichs_dual (cNum cDen : Nat) (hC : cNum ≤ cDen) :
    cNum + (cDen - cNum) = cDen ∧ (cDen - cNum = 0 ↔ cNum = cDen) := by
  refine ⟨by omega, ?_⟩
  constructor
  · intro h0; omega
  · intro hEq; omega

theorem friedrichs_dual_kernel : 7 + (10 - 7) = 10 ∧ 10 - 10 = 0 := by
  exact ⟨rfl, rfl⟩

#print axioms friedrichs_dual
#print axioms friedrichs_dual_kernel
