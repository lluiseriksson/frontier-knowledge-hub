/-!
# TensorLean Tiled GPU Kernel Global-Thread Index Bounds & Recovery (arXiv:2612.05654)
Original paper: Wei Qiang, Ganxiang Yang, Yi Rong, Ronghui Gu,
*TensorLean: Formal Verification of Production GPU Kernels*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal GPU Thread-Index Bounds & Bijection proving for block `b < gridDim` and thread `t < blockDim`, the linear global index `gid = b * blockDim + t` satisfies strict buffer safety `gid < gridDim * blockDim` and exact coordinate recovery `gid / blockDim = b` and `gid % blockDim = t`:
2. Zero-axiom `[]` `(gridDim = 8, blockDim = 32, b = 5, t = 19 -> gid = 179 < 256)` TensorLean GPU kernel.
-/

theorem tensorlean_gpu (b gridDim t blockDim : Nat)
    (hB : b < gridDim) (hT : t < blockDim) :
    b * blockDim + t < gridDim * blockDim ∧
    (b * blockDim + t) / blockDim = b ∧
    (b * blockDim + t) % blockDim = t := by
  have hStep : (b + 1) * blockDim ≤ gridDim * blockDim := Nat.mul_le_mul_right blockDim hB
  have hExp : (b + 1) * blockDim = b * blockDim + blockDim := by
    rw [Nat.add_mul, Nat.one_mul]
  have hLt : b * blockDim + t < gridDim * blockDim := by omega
  have hPos : 0 < blockDim := by omega
  have hDiv : (b * blockDim + t) / blockDim = b := by
    rw [Nat.add_comm, Nat.mul_comm, Nat.add_mul_div_left _ _ hPos, Nat.div_eq_of_lt hT, Nat.zero_add]
  have hMod : (b * blockDim + t) % blockDim = t := by
    rw [Nat.add_comm, Nat.mul_comm, Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt hT]
  exact ⟨hLt, hDiv, hMod⟩

theorem tensorlean_gpu_kernel :
    5 * 32 + 19 < 8 * 32 ∧ (5 * 32 + 19) / 32 = 5 ∧ (5 * 32 + 19) % 32 = 19 := by
  exact ⟨by decide, rfl, rfl⟩

#print axioms tensorlean_gpu
#print axioms tensorlean_gpu_kernel
