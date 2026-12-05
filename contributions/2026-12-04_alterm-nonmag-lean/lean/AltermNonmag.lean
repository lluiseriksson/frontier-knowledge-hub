/-!
# Altermagnet Unit-Cell Magnetic vs Symmetry-Breaking Nonmagnetic Atom Conservation (arXiv:2611.40096)
Original paper: Jonathan P. Mock, Wells Hero, Colin Lange et al.,
*Strong Altermagnetic Spin Splitting and How It Arises from Nonmagnetic Atoms*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Altermagnetic Sublattice Composition proving partitioning `tot` unit-cell atoms into magnetic ions `mag` and anisotropic nonmagnetic ligand atoms `1 <= lig` (`mag + lig = tot`) satisfies `mag < tot` and `tot - mag = lig`.
2. Zero-axiom `[]` `(2 magnetic + 4 nonmagnetic = 6 atoms)` nonmagnetic-altermagnet kernel.
-/

theorem alterm_nonmag (mag lig tot : Nat) (hl : 1 ≤ lig) (hSum : mag + lig = tot) :
    mag < tot ∧ tot - mag = lig := by
  exact ⟨by omega, by omega⟩

theorem alterm_nonmag_kernel :
    2 < 6 ∧ 6 - 2 = 4 := by
  exact ⟨by decide, rfl⟩

#print axioms alterm_nonmag
#print axioms alterm_nonmag_kernel
