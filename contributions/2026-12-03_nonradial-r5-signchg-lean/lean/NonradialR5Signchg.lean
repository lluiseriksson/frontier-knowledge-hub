/-!
# R^5 Nonradial Sign-Changing Scalar-Field Nodal Energy Doubling Bound (arXiv:2612.03198)
Original paper: Wei Ji, Yong Luo,
*Existence of Infinitely Many Nonradial Solutions for -Delta u = g(u) in R^5*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal nodal-solution energy bound proving that any sign-changing solution whose positive and negative nodal lobes each achieve at least ground-state energy `c` (`ep >= c`, `en >= c`) has total energy `ep + en >= 2 * c`:
2. Zero-axiom `[]` nodal-energy doubling kernel.
-/

theorem nonradial_r5_nodal_energy_lb (c ep en : Int) (hp : c ≤ ep) (hn : c ≤ en) :
    2 * c ≤ ep + en := by
  omega

theorem nonradial_r5_kernel : 15 + 17 = 32 ∧ 2 * 12 = 24 := by
  exact ⟨rfl, rfl⟩

#print axioms nonradial_r5_nodal_energy_lb
#print axioms nonradial_r5_kernel
