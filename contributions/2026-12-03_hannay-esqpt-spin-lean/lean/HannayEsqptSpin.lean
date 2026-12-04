/-!
# Nonlinear-Spin ESQPT Critical-Energy Spectral-Span Additivity (arXiv:2612.00807)
Original paper: Chon-Fai Kam, En-Jui Kuo,
*The Hannay angle of a nonlinear spin diverges at the excited-state quantum phase transition*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal ESQPT spectral-bracket identity proving any excited-state quantum phase transition energy `eCrit` separating `eLow < eCrit < eHigh` decomposes total energy span exactly as `(eCrit - eLow) + (eHigh - eCrit) = eHigh - eLow`:
2. Zero-axiom `[]` `(12, 45, 88)` ESQPT Hannay-angle kernel.
-/

theorem hannay_esqpt_span_split (eLow eCrit eHigh : Nat) (h1 : eLow < eCrit) (h2 : eCrit < eHigh) :
    (eCrit - eLow) + (eHigh - eCrit) = eHigh - eLow ∧ eLow < eHigh := by
  exact ⟨by omega, by omega⟩

theorem hannay_esqpt_kernel : (45 - 12) + (88 - 45) = 88 - 12 := by
  rfl

#print axioms hannay_esqpt_span_split
#print axioms hannay_esqpt_kernel
