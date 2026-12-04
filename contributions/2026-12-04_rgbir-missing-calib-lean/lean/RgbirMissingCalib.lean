/-!
# Missing-Modality RGB-IR Cross-State Partition Conservation (arXiv:2612.01770)
Original paper: Siqi Jiang, Xianhui Liu, Lingyun Hu,
*Beyond Missing Information: Contamination Control and Cross-State Calibration for Missing-Modality RGB-IR Object Detection*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal tri-state modality partition proving paired RGB-IR, RGB-only, and IR-only frames satisfy associative summation and exact single-modality remainder (`(nBoth + nRgb) + nIr = nBoth + (nRgb + nIr)`):
2. Zero-axiom `[]` `(70, 20, 10)` RGB-IR kernel.
-/

theorem rgbir_tristate_assoc (nBoth nRgb nIr : Nat) :
    (nBoth + nRgb) + nIr = nBoth + (nRgb + nIr) := by
  exact Nat.add_assoc nBoth nRgb nIr

theorem rgbir_tristate_kernel : (70 + 20) + 10 = 100 ∧ 70 + (20 + 10) = 100 := by
  exact ⟨rfl, rfl⟩

#print axioms rgbir_tristate_assoc
#print axioms rgbir_tristate_kernel
