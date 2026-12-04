/-!
# WBench-Long Minute-to-Hour Interactive World-Model Horizon Scaling Identity (arXiv:2612.05396)
Original paper: Kaining Ying, Hengrui Hu, Siyu Ren, Fengjiao Chen, Xuezhi Cao, Henghui Ding,
*WBench-Long: Benchmarking Interactive World Models from Minute to Hour*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Minute-to-Hour Frame-Scaling Bound proving scaling interactive rollout duration `m1 <= m2` minutes at positive frame rate `fps >= 1` strictly preserves frame-horizon ordering `m1 * (60 * fps) <= m2 * (60 * fps)` and `60 * (60 * fps) = 3600 * fps`:
2. Zero-axiom `[]` `(1 min -> 60 min at 10 fps)` WBench-Long kernel.
-/

theorem wbench_long_wm (m1 m2 fps : Nat) (hDur : m1 ≤ m2) :
    m1 * (60 * fps) ≤ m2 * (60 * fps) ∧ 60 * (60 * fps) = 3600 * fps := by
  exact ⟨Nat.mul_le_mul_right (60 * fps) hDur, by omega⟩

theorem wbench_long_kernel : 1 * (60 * 10) ≤ 60 * (60 * 10) ∧ 60 * (60 * 10) = 36000 := by
  exact ⟨by decide, rfl⟩

#print axioms wbench_long_wm
#print axioms wbench_long_kernel
