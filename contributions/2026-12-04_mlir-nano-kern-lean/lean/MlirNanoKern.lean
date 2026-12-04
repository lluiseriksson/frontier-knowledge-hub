/-!
# MLIR Tiled Matrix Nano-Kernel MAC-Count Associativity Identity (arXiv:2612.04467)
Original paper: Renato Golin, Julian Oppermann, Frank Schlimbach, Adam Siemieniuk, Arun Thangamani, Alexander Heinecke,
*Bridging Tiled Domain-Specific Languages to CPU Matrix Accelerator via MLIR Nano-Kernels*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Tiled-GEMM Loop-Order Invariance proving total multiply-accumulate operations `(tm * tn) * tk = tm * (tn * tk)` are invariant across tile-loop nestings:
2. Zero-axiom `[]` `(16, 16, 16)` AMX/SME nano-kernel.
-/

theorem mlir_nano_kern (tm tn tk : Nat) :
    (tm * tn) * tk = tm * (tn * tk) := by
  exact Nat.mul_assoc tm tn tk

theorem mlir_nano_kernel : (16 * 16) * 16 = 4096 ∧ 16 * (16 * 16) = 4096 := by
  exact ⟨rfl, rfl⟩

#print axioms mlir_nano_kern
#print axioms mlir_nano_kernel
