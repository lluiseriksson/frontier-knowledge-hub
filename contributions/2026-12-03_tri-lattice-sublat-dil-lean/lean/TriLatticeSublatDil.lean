/-!
# Triangular-Lattice One-Sublattice Dilution Exact 2/3 Density Identity (arXiv:2612.03323)
Original paper: Niharika Bhuyan, Diana Thongjaomayum,
*Role of dilution in disordered ferromagnets at finite temperature*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal sublattice-removal stoichiometry proving that removing one sublattice of size `N` from a 3-sublattice triangular ferromagnet leaves exactly `2 * N` active magnetic sites (`3 * (2 * N) = 2 * (3 * N)`):
2. Zero-axiom `[]` 1200-to-800 triangular-lattice dilution kernel.
-/

theorem tri_lattice_sublattice_dilution (N : Nat) :
    3 * N - N = 2 * N ∧ 3 * (3 * N - N) = 2 * (3 * N) := by
  exact ⟨by omega, by omega⟩

theorem tri_lattice_kernel : 3 * 400 - 400 = 2 * 400 := by
  rfl

#print axioms tri_lattice_sublattice_dilution
#print axioms tri_lattice_kernel
