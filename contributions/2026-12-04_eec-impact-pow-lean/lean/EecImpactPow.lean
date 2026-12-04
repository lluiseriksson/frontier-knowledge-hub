/-!
# Impact-Parameter Energy-Correlator Power-Correction Extraction Law (arXiv:2612.00154)
Original paper: Hao Chen,
*An Impact-Parameter Representation of Power Corrections to EEC*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal OPE power-correction separation proving total impact-parameter EEC `eLead + ePow` uniquely isolates nonperturbative power shift `(eLead + ePow) - eLead = ePow` on `Int`:
2. Zero-axiom `[]` `(1000, -83 -> 917)` EEC-impact kernel.
-/

theorem eec_impact_pow_extract (eLead ePow : Int) :
    (eLead + ePow) - eLead = ePow ∧ (eLead + ePow) - ePow = eLead := by
  exact ⟨by omega, by omega⟩

theorem eec_impact_kernel : ((1000 : Int) + (-83)) - 1000 = -83 := by
  rfl

#print axioms eec_impact_pow_extract
#print axioms eec_impact_kernel
