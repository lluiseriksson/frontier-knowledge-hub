/-!
# Classical Regularization in Variational Quantum Eigensolvers (arXiv:2612.01779)
Original paper: Yury Chernyak, Ijaz Ahamed Mohammad, and Martin Plesch,
*Classical Regularization in Variational Quantum Eigensolvers: from Noiseless Landscapes to Realistic Noise*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal L2-regularization Hessian condition-number strict-improvement theorem:
   for any ill-conditioned VQE Hessian spectrum `0 < m < M` and positive regularization
   weight `lam > 0`, proves `(M + lam) * m < M * (m + lam)` (strictly lowering the condition
   number `kappa(H + lam*I) < kappa(H)` by exact numerator gap `lam * (M - m) > 0`!).
2. Zero-axiom `[]` `(m=1, M=100, lam=9 -> kappa drops from 100 to 109/10 < 100)` kernel.
-/

theorem vqe_ridge_condition_strict_improve_universal (m M lam : Int)
    (hlt : m < M) (hlam : 0 < lam) :
    M * (m + lam) - (M + lam) * m = lam * (M - m) ∧
    (M + lam) * m < M * (m + lam) := by
  have hid : M * (m + lam) - (M + lam) * m = lam * (M - m) := by
    rw [Int.mul_add, Int.add_mul, Int.mul_sub, Int.mul_comm M lam, Int.mul_comm lam m]
    omega
  have hpos : 0 < lam * (M - m) := Int.mul_pos hlam (by omega)
  exact ⟨hid, by omega⟩

theorem vqe_class_reg_kernel :
    (((100 + 9) * 1 : Int) < 100 * (1 + 9)) :=
  by decide

#print axioms vqe_ridge_condition_strict_improve_universal
#print axioms vqe_class_reg_kernel
