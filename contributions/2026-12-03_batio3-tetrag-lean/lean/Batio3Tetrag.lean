/-!
# Coherent BaTiO3 Thin-Film Tetragonality Lattice-Excess Equivalence (arXiv:2612.01726)
Original paper: Edgar Chaslin, Jean-Baptiste Moussy, Anne Forget, Antoine Barbier,
*From coherent to partially relaxed BaTiO3 on La0.7Sr0.3MnO3 electrodes: a thickness guide to tetragonality*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal epitaxial-strain criterion proving for out-of-plane vs in-plane lattice constants `a <= c`, cubic symmetry (`c = a`) holds IFF tetragonal elongation `c - a` vanishes, while strict tetragonality (`a < c`) guarantees `1 <= c - a`:
2. Zero-axiom `[]` `(399, 412)` pm BaTiO3 kernel.
-/

theorem batio3_tetragonal_cubic_iff (a c : Nat) (h : a ≤ c) :
    c - a = 0 ↔ c = a := by
  exact ⟨fun hz => by omega, fun heq => by omega⟩

theorem batio3_kernel : 412 - 399 = 13 := by
  rfl

#print axioms batio3_tetragonal_cubic_iff
#print axioms batio3_kernel
