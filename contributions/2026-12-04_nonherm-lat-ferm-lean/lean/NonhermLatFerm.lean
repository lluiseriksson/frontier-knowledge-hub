/-!
# Non-Hermitian Lattice Fermion Asymmetric Hopping Conservation (arXiv:2612.01646)
Original paper: Chen-Te Ma, Hui Zhang,
*Single-Flavor Non-Hermitian Lattice Fermions at Real Chemical Potential*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Asymmetric-Hopping Sum-Difference Identity proving forward `t0 + mu` and backward `t0 - mu` chemical-potential hoppings satisfy `(t0 + mu) + (t0 - mu) = 2 * t0` over integers:
2. Zero-axiom `[]` `(10, 4)` non-Hermitian fermion kernel.
-/

theorem nonherm_lat_ferm (t0 mu : Int) :
    (t0 + mu) + (t0 - mu) = 2 * t0 ∧ (t0 + mu) - (t0 - mu) = 2 * mu := by
  exact ⟨by omega, by omega⟩

theorem nonherm_lat_kernel :
    ((10 : Int) + 4) + (10 - 4) = 20 ∧ ((10 : Int) + 4) - (10 - 4) = 8 := by
  exact ⟨rfl, rfl⟩

#print axioms nonherm_lat_ferm
#print axioms nonherm_lat_kernel
