/-!
# SplatAtlas Reusable Gaussian-Splatting State-Matrix Scaling Identity (arXiv:2612.03433)
Original paper: Xuan Lin, Qingshan Xu, Yuexin Ma, Chang Tang, Kun Sun,
*SplatAtlas: A Reusable State-Level Benchmark for Gaussian Splatting*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal benchmark-grid scaling proving adding one new 3DGS method across `S` common benchmark scenes adds exact `S` linked trained states (`(M + 1) * S - M * S = S`):
2. Zero-axiom `[]` `30 x 31 = 930` SplatAtlas benchmark kernel.
-/

theorem splatatlas_method_grid_step (M S : Nat) :
    (M + 1) * S - M * S = S := by
  rw [Nat.add_mul, Nat.one_mul]
  omega

theorem splatatlas_930_kernel : 30 * 31 = 930 := by
  rfl

#print axioms splatatlas_method_grid_step
#print axioms splatatlas_930_kernel
