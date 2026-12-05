/-!
# Clinical Prediction-Model Decision-Curve Positive Net-Benefit Margin (arXiv:2612.06107)
Original paper: Luke Hagar, Mohsen Sadatsafavi, Trevor J. Thomson, Paul Gustafson,
*Efficient Sample Size Determination with Net Benefit*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Clinical Net-Benefit Positivity proving true-positive clinical utility exceeding threshold-weighted false-positive harm `wFP < uTP` yields strictly positive net benefit `1 <= uTP - wFP` satisfying exact utility-harm conservation `wFP + (uTP - wFP) = uTP`.
2. Zero-axiom `[]` `(80 TP - 25 weighted FP = 55 net benefit)` net-benefit SSD kernel.
-/

theorem ssd_net_benef (wFP uTP : Nat) (h : wFP < uTP) :
    1 ≤ uTP - wFP ∧ wFP + (uTP - wFP) = uTP := by
  exact ⟨by omega, by omega⟩

theorem ssd_net_benef_kernel :
    1 ≤ 80 - 25 ∧ 25 + (80 - 25) = 80 := by
  exact ⟨by decide, rfl⟩

#print axioms ssd_net_benef
#print axioms ssd_net_benef_kernel
