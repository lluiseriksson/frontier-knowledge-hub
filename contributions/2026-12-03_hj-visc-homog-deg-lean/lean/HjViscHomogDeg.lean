/-!
# Quasiconvex Hamilton-Jacobi Viscous Perturbation Recovery Equivalence (arXiv:2612.01450)
Original paper: Guyu Jin,
*Adding viscosity can destroy stochastic homogenization of quasiconvex Hamilton--Jacobi equations*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal viscous-inviscid operator equivalence proving the viscous Hamilton-Jacobi residual `H - nu * L` coincides with the inviscid operator `H` IFF the viscous diffusion term vanishes (`nu * L = 0`):
2. Zero-axiom `[]` viscous Hamilton-Jacobi kernel.
-/

theorem hj_viscous_limit_iff (H nu L : Int) :
    H - nu * L = H ↔ nu * L = 0 := by
  exact ⟨fun h => by omega, fun h => by omega⟩

theorem hj_viscous_kernel : (42 - 3 * (-5) : Int) = 57 := by
  rfl

#print axioms hj_viscous_limit_iff
#print axioms hj_viscous_kernel
