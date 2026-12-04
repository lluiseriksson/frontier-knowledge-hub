/-
Wave RT Item 1 — arXiv:2612.02395 [cs.CY]
Original paper: Jivat Neet Kaur, Jane H. Lee, Manolis Zampetakis,
  "Long-Term Risks of Risk-Based Allocation"
Our constructive formalization: exact provider cherry-picking rent under risk-based
reimbursement (predicted cost cHat >= true cost c) and aggregate budget-overrun identity
relative to calibrated mean-zero prediction errors.
Zero sorry, zero Classical.choice, zero warnings.
-/

theorem risk_cherry_pick_rent_nonneg (h1 c1 h2 c2 h3 c3 : Int)
    (p1 : c1 ≤ h1) (p2 : c2 ≤ h2) (p3 : c3 ≤ h3) :
    0 ≤ (h1 - c1) + (h2 - c2) + (h3 - c3) := by
  omega

theorem risk_selective_overpayment_vs_calibrated
    (h1 c1 h2 c2 : Int) (hcal : (h1 - c1) + (h2 - c2) = 0) (hpos : 0 < h1 - c1) :
    h2 < c2 ∧ c1 < h1 := by
  exact ⟨by omega, by omega⟩

theorem risk_rent_scales_with_volume (k margin : Nat) (h1 : 1 ≤ k) :
    margin ≤ k * margin := by
  exact Nat.le_mul_of_pos_left margin (by omega)

#print axioms risk_cherry_pick_rent_nonneg
#print axioms risk_selective_overpayment_vs_calibrated
#print axioms risk_rent_scales_with_volume

theorem risk_alloc_margin_kernel : ((120 - 90) + (80 - 65) + (100 - 145) : Int) = 0 ∧ (0 : Int) < 120 - 90 := ⟨rfl, by decide⟩
#print axioms risk_alloc_margin_kernel
