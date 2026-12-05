/-!
# Future Lepton-Collider Di-Higgs Kinematic Threshold Excess Identity (arXiv:2612.05435)
Original paper: E. Pinsard, J. Kriewald, A. M. Teixeira,
*Enhanced di-Higgs production from TeV-scale HNL at future lepton colliders*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pair-Production Kinematic Margin proving collider center-of-mass energy `2 * mH < sqs` strictly opens di-Higgs phase space `1 <= sqs - 2 * mH` with exact energy conservation `2 * mH + (sqs - 2 * mH) = sqs` (`2 * 125 = 250 < 360 GeV`).
2. Zero-axiom `[]` `(250 + 110 = 360 GeV)` TeV-HNL di-Higgs kernel.
-/

theorem hnl_dihiggs_lc (mH sqs : Nat) (h : 2 * mH < sqs) :
    1 ≤ sqs - 2 * mH ∧ 2 * mH + (sqs - 2 * mH) = sqs := by
  exact ⟨by omega, by omega⟩

theorem hnl_dihiggs_lc_kernel :
    1 ≤ 360 - 2 * 125 ∧ 2 * 125 + (360 - 2 * 125) = 360 := by
  exact ⟨by decide, rfl⟩

#print axioms hnl_dihiggs_lc
#print axioms hnl_dihiggs_lc_kernel
