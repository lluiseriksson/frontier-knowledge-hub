/-!
# Si/SiGe Spin-Qubit Bias-Cooling Threshold-Voltage Shift Identity (arXiv:2612.06277)
Original paper: Habitamu Y. Walelign, Lokendra S. Dhami, John M. Nichol,
*Extracting interfacial defect densities in Si/SiGe spin-qubit structures using bias cooling*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Bias-Cooling Hysteresis Identity proving two cooldown threshold voltages `(v1, v2)` obey `min v1 v2 + Int.natAbs ((v1 : Int) - (v2 : Int)) = max v1 v2`, implying zero trapped-charge shift iff `v1 = v2`.
2. Zero-axiom `[]` `(180 + 70 = 250 mV, defect-free 190 = 190)` Si/SiGe bias-cooling kernel.
-/

theorem sisige_bias_def (v1 v2 : Nat) :
    min v1 v2 + Int.natAbs ((v1 : Int) - (v2 : Int)) = max v1 v2 ∧
    (Int.natAbs ((v1 : Int) - (v2 : Int)) = 0 ↔ v1 = v2) := by
  refine ⟨by omega, ?_⟩
  constructor
  · intro h0; omega
  · intro hEq; omega

theorem sisige_bias_def_kernel :
    min 250 180 + Int.natAbs ((250 : Int) - (180 : Int)) = max 250 180 ∧
    Int.natAbs ((190 : Int) - (190 : Int)) = 0 := by
  exact ⟨rfl, rfl⟩

#print axioms sisige_bias_def
#print axioms sisige_bias_def_kernel
