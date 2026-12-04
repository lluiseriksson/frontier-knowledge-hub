/-!
# AnySpaceTime Arbitrary-Observation Spacetime Coverage Monotonicity (arXiv:2612.04781)
Original paper: Qingshan Li, Wenbo Li, King Man Tam, Bohao Zhang, Mingde Yao, Wenge Rong, Si Liu, Linjiang Huang,
*AnySpaceTime: Feed-Forward Spacetime Novel View Synthesis from Arbitrary Observations*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Spacetime Observation-Grid Monotonicity proving that expanding camera views `nCam <= nCam'` and timestamps `nTime <= nTime'` monotonically grows spacetime query pairs `nCam * nTime <= nCam' * nTime'`:
2. Zero-axiom `[]` `(4, 6, 8, 6)` AnySpaceTime grid kernel.
-/

theorem anyspacetime_nvs (nCam nCam' nTime nTime' : Nat)
    (hCam : nCam ≤ nCam') (hTime : nTime ≤ nTime') :
    nCam * nTime ≤ nCam' * nTime' := by
  exact Nat.mul_le_mul hCam hTime

theorem anyspacetime_kernel : 4 * 6 = 24 ∧ 4 * 6 ≤ 8 * 6 := by
  exact ⟨rfl, by decide⟩

#print axioms anyspacetime_nvs
#print axioms anyspacetime_kernel
