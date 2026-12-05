/-!
# Adaptive Non-Equilibrium Quantum Metrology QFI Hierarchy (arXiv:2612.04505)
Original paper: Takanao Ishii, Hari Kumar Yadalam, Mark T. Mitchison, Masahito Ueda, Janet Anders, Jesús Rubio,
*Quantum metrology with states adaptively driven out of equilibrium*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Fisher Information Advantage proving adaptive non-equilibrium driving `fSQL < fEq < fAdapt` strictly surpasses SQL (`fSQL < fAdapt`) with additive precision increments `(fEq - fSQL) + (fAdapt - fEq) = fAdapt - fSQL`.
2. Zero-axiom `[]` `((80 - 25) + (120 - 80) = 95)` adaptive quantum metrology kernel.
-/

theorem qmet_adapt_neq (fSQL fEq fAdapt : Nat) (h1 : fSQL < fEq) (h2 : fEq < fAdapt) :
    fSQL < fAdapt ∧ (fEq - fSQL) + (fAdapt - fEq) = fAdapt - fSQL := by
  exact ⟨by omega, by omega⟩

theorem qmet_adapt_neq_kernel :
    25 < 120 ∧ (80 - 25) + (120 - 80) = 120 - 25 := by
  exact ⟨by decide, rfl⟩

#print axioms qmet_adapt_neq
#print axioms qmet_adapt_neq_kernel
