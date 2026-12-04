/-!
# ShiftBench Industrial Visual Anomaly Detection AUROC Drop Bound (arXiv:2612.00491)
Original paper: Farhad Nouri, Niloufar Alipour Talemi, Fatemeh Afghah, Joseph Camp, Hossein Kashiani,
*ShiftBench: A Robustness Benchmark for Industrial Visual Anomaly Detection under Distribution Shift*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Distribution-Shift AUROC Degradation Bound proving positive shift drop `drop >= 1` with `aurocShift + drop = aurocId` implies `aurocShift < aurocId`:
2. Zero-axiom `[]` `(79, 95, 16)` ShiftBench kernel.
-/

theorem shiftbench_anom_drop (aurocId aurocShift drop : Nat)
    (hDrop : aurocShift + drop = aurocId) (hPos : 1 ≤ drop) :
    aurocShift < aurocId := by
  omega

theorem shiftbench_anom_kernel : 79 + 16 = 95 ∧ 79 < 95 := by
  exact ⟨rfl, by decide⟩

#print axioms shiftbench_anom_drop
#print axioms shiftbench_anom_kernel
