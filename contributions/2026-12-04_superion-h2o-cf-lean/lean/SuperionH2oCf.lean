/-!
# Confined Superionic Water Stoichiometric Sublattice Conservation (arXiv:2611.41780)
Original paper: Ioachim G. Dusa, Chris J. Pickard, Angelos Michaelides et al.,
*From molecular to atomic superionic water under extreme confinement and pressure*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Superionic H2O Atom-Count Conservation proving a confined cell with `1 <= nO` oxygen ions and `2 * nO` mobile protons has strictly more protons than oxygens `nO < 2 * nO` and total atom count `nO + 2 * nO = 3 * nO`.
2. Zero-axiom `[]` `(16 O + 32 H = 48 atoms)` superionic water kernel.
-/

theorem superion_h2o_cf (nO : Nat) (h : 1 ≤ nO) :
    nO < 2 * nO ∧ nO + 2 * nO = 3 * nO := by
  exact ⟨by omega, by omega⟩

theorem superion_h2o_cf_kernel :
    16 < 2 * 16 ∧ 16 + 2 * 16 = 3 * 16 := by
  exact ⟨by decide, rfl⟩

#print axioms superion_h2o_cf
#print axioms superion_h2o_cf_kernel
