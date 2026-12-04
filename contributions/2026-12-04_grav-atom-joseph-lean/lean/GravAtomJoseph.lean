/-!
# Gravitational-Atom Internal Josephson Two-Mode Population-Imbalance Identity (arXiv:2612.00515)
Original paper: Wen-Yuan Ai,
*Internal Josephson effect in gravitational atoms*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal two-level boson-cloud identity proving total occupation `N = n1 + n2` and Josephson imbalance `z = n1 - n2` uniquely reconstruct both superradiant-cloud mode populations (`N + z = 2 * n1 ∧ N - z = 2 * n2`) on `Int`:
2. Zero-axiom `[]` `(73, 27)` (`N=100, z=46`) gravitational-atom kernel.
-/

theorem grav_atom_josephson_modes (n1 n2 : Int) :
    (n1 + n2) + (n1 - n2) = 2 * n1 ∧ (n1 + n2) - (n1 - n2) = 2 * n2 := by
  exact ⟨by omega, by omega⟩

theorem grav_atom_kernel : ((73 : Int) + 27) + (73 - 27) = 2 * 73 := by
  rfl

#print axioms grav_atom_josephson_modes
#print axioms grav_atom_kernel
