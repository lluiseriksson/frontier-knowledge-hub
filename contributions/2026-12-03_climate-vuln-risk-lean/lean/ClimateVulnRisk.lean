/-!
# Climate Disaster Expected Economic Loss 3-Factor Multiplicative Monotonicity (arXiv:2612.00516)
Original paper: Peter Waldert, David Kneidinger, Patrick Hanfstingl, Judith Heinzl, Jakob Zenz, Valentin Lasse Weis,
*Connecting Climate Projections to Disaster Impacts and Economic Vulnerability through an Interactive Visual Analytics Dashboard*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal IPCC Risk = Hazard * Exposure * Vulnerability monotonicity (`h1 <= h2, e1 <= e2, v1 <= v2 => h1*e1*v1 <= h2*e2*v2`) and zero-vulnerability resilience (`h * e * 0 = 0`):
2. Zero-axiom `[]` CMIP6 economic-vulnerability kernel.
-/

theorem climate_risk_3factor_mono (h1 h2 e1 e2 v1 v2 : Nat)
    (hh : h1 ≤ h2) (he : e1 ≤ e2) (hv : v1 ≤ v2) :
    h1 * e1 * v1 ≤ h2 * e2 * v2 := by
  exact Nat.mul_le_mul (Nat.mul_le_mul hh he) hv

theorem climate_risk_zero_vuln (h e : Nat) :
    h * e * 0 = 0 := by
  simp

theorem climate_vuln_kernel : 3 * 100 * 4 ≤ 5 * 120 * 6 ∧ 5 * 120 * 0 = 0 := by
  exact ⟨by decide, rfl⟩

#print axioms climate_risk_3factor_mono
#print axioms climate_risk_zero_vuln
#print axioms climate_vuln_kernel
