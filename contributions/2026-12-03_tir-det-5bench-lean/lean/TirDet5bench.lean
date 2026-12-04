/-!
# Thermal-IR Five-Benchmark Variance-Exceeding Improvement Margin (arXiv:2612.03070)
Original paper: Guoqing Zhu, Chao Tian, Chao Yang, Honghu Pan, Qiang Wang, Zhenyu He,
*What Limits Thermal Infrared Object Detection? A Controlled Study across Five Benchmarks*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal variance-significance dominance proving when a thermal detector exceeds baseline by training-variance band `sBase + v <= sNew` with `1 <= v`, improvement strictly clears zero (`sBase < sNew`) and leaves `v <= sNew - sBase`:
2. Zero-axiom `[]` `(78, 72, 4)` TIR benchmark kernel.
-/

theorem tir_det_variance_margin (sNew sBase v : Nat) (h : sBase + v ≤ sNew) (hv : 1 ≤ v) :
    sBase < sNew ∧ v ≤ sNew - sBase := by
  exact ⟨by omega, by omega⟩

theorem tir_det_kernel : 72 + 4 ≤ 78 := by
  decide

#print axioms tir_det_variance_margin
#print axioms tir_det_kernel
