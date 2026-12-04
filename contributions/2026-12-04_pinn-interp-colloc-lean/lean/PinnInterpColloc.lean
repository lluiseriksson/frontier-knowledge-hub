/-!
# PINN Interpolant-Flow Interior-vs-Boundary Collocation Conservation (arXiv:2612.00900)
Original paper: Congying Chang, Shilun Wei, Kejun Tang, Zhengan Yao, Zhihong Xia,
*A Learnable Interpolant Flow Sampling Method for Physics-Informed Neural Networks*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal collocation-budget conservation proving shifting `d <= nBnd` adaptive collocation points from boundary to high-residual PDE interior preserves total sample budget (`(nInt + d) + (nBnd - d) = nInt + nBnd`):
2. Zero-axiom `[]` `(800, 200, 50)` PINN-collocation kernel.
-/

theorem pinn_colloc_rebal (nInt nBnd d : Nat) (h : d ≤ nBnd) :
    (nInt + d) + (nBnd - d) = nInt + nBnd := by
  omega

theorem pinn_colloc_kernel : (800 + 50) + (200 - 50) = 1000 ∧ 800 + 200 = 1000 := by
  exact ⟨rfl, rfl⟩

#print axioms pinn_colloc_rebal
#print axioms pinn_colloc_kernel
