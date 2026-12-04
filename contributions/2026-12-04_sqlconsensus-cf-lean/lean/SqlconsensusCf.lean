/-!
# SQLConsensus Structural-and-Execution Agreement Confidence Sandwich Bound (arXiv:2612.05176)
Original paper: Jaeyun Park, Yongbin Choi, Donghee Choi, Mujeen Sung,
*SQLConsensus: Confidence Estimation in Text-to-SQL from Structural and Execution Agreement*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Dual-Agreement Confidence Sandwich proving combining structural agreement `cS` and execution agreement `cE` (`cS <= cE`) with weights `wS + wE = wT` satisfies `wT * cS <= wS * cS + wE * cE <= wT * cE`:
2. Zero-axiom `[]` `(wS = 40, wE = 60, cS = 70, cE = 90)` SQLConsensus kernel.
-/

theorem sqlconsensus_cf (wS wE wT cS cE : Nat)
    (hW : wS + wE = wT) (hOrd : cS ≤ cE) :
    wT * cS ≤ wS * cS + wE * cE ∧ wS * cS + wE * cE ≤ wT * cE := by
  have h1 : wT * cS = wS * cS + wE * cS := by rw [← hW, Nat.add_mul]
  have h2 : wT * cE = wS * cE + wE * cE := by rw [← hW, Nat.add_mul]
  have hL : wE * cS ≤ wE * cE := Nat.mul_le_mul_left wE hOrd
  have hU : wS * cS ≤ wS * cE := Nat.mul_le_mul_left wS hOrd
  exact ⟨by omega, by omega⟩

theorem sqlconsensus_kernel :
    100 * 70 ≤ 40 * 70 + 60 * 90 ∧ 40 * 70 + 60 * 90 ≤ 100 * 90 := by
  exact ⟨by decide, by decide⟩

#print axioms sqlconsensus_cf
#print axioms sqlconsensus_kernel
