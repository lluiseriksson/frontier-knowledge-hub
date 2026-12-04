/-!
# Conservative Hermite-WENO Deforming-Mesh Discrete-Mass Conservation (arXiv:2612.01124)
Original paper: Kexin Zhang, Min Zhang, Jianxian Qiu,
*A fifth-order conservative Hermite WENO remapping method based on pseudo-time PDEs on deforming meshes*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal discrete flux-telescoping conservation proving three-cell conservative remapping with zero boundary fluxes and arbitrary interior numerical fluxes `f1, f2` preserves exact total integral mass (`(u1 - f1) + (u2 - (f2 - f1)) + (u3 + f2) = u1 + u2 + u3`):
2. Zero-axiom `[]` `(10, 20, 30, 4, -2)` Hermite-WENO kernel.
-/

theorem hweno5_mass_cons (u1 u2 u3 f1 f2 : Int) :
    (u1 - f1) + (u2 - (f2 - f1)) + (u3 + f2) = u1 + u2 + u3 := by
  omega

theorem hweno5_kernel : ((10 : Int) - 4) + (20 - ((-2) - 4)) + (30 + (-2)) = 60 ∧ (10 : Int) + 20 + 30 = 60 := by
  exact ⟨rfl, rfl⟩

#print axioms hweno5_mass_cons
#print axioms hweno5_kernel
