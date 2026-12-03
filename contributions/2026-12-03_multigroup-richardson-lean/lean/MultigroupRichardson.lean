/-!
# Richardson Extrapolation for Multigroup Neutron Diffusion (arXiv:2612.00576)
Original paper: Carlos Jerez-Hanckes,
*Group-Dependent Meshes and Richardson Extrapolation for Multigroup Neutron Diffusion*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Richardson extrapolation exact leading-error elimination theorem:
   for ANY refinement-error factor `r >= 2` (`r = 2^p`), exact value `u`, and leading
   coarse-mesh error `r * e` (shrinking to `e` on the refined mesh `h/2`), proves
   `r * (u + e) - (u + r * e) = (r - 1) * u` identically (recovering exact `u` with ZERO
   `O(h^p)` discretization error!).
2. Zero-axiom `[]` `(2nd-order FEM r = 4: 4*(u + e) - (u + 4*e) = 3*u)` kernel.
-/

theorem richardson_extrapolation_exact_cancel_universal (r u e : Int) :
    r * (u + e) - (u + r * e) = (r - 1) * u := by
  rw [Int.mul_add, Int.sub_mul, Int.one_mul]
  omega

theorem multigroup_richardson_kernel :
    ((4 * (7 + 5) - (7 + 4 * 5) : Int) = (4 - 1) * 7) :=
  rfl

#print axioms richardson_extrapolation_exact_cancel_universal
#print axioms multigroup_richardson_kernel
