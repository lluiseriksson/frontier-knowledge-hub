/-!
# EGSplat Sparse-View 3DGS Multiview-Pair Evidence Scaling Identity (arXiv:2612.05541)
Original paper: Tanveer Younis, Zhanglin Cheng,
*EGSplat: Multiview Evidence-Guided Optimization for Sparse-View 3D Gaussian Splatting*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Sparse-View Evidence-Pair Growth proving adding one extra training view to `n >= 1` existing sparse views increases `2 * pairs` by exactly `2 * n`: `(n + 1) * n = n * (n - 1) + 2 * n`:
2. Zero-axiom `[]` `(n = 6 -> 7*6 = 6*5 + 12)` EGSplat multiview kernel.
-/

theorem egsplat_sparse (n : Nat) (hN : 1 ≤ n) :
    (n + 1) * n = n * (n - 1) + 2 * n := by
  have h1 : n * (n - 1) + n = n * n := by
    calc n * (n - 1) + n = n * (n - 1) + n * 1 := by rw [Nat.mul_one]
      _ = n * ((n - 1) + 1) := (Nat.mul_add n (n - 1) 1).symm
      _ = n * n := by rw [Nat.sub_add_cancel hN]
  have h2 : (n + 1) * n = n * n + n := by
    rw [Nat.add_mul, Nat.one_mul]
  omega

theorem egsplat_kernel : (6 + 1) * 6 = 6 * (6 - 1) + 2 * 6 := by
  rfl

#print axioms egsplat_sparse
#print axioms egsplat_kernel
