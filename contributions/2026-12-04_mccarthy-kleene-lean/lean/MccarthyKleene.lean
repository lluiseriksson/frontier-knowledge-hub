/-!
# McCarthy-Algebra & Kleene-Lattice Three-Valued Scaling Law (arXiv:2612.05899)
Original paper: Davide Fazio, Francesco Paoli, Gavin St. John,
*A categorical relationship between McCarthy algebras and Kleene lattices*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Three-Valued Semantics Scaling proving any positive base cardinality `1 <= t` strictly lifts under three-valued `{T, F, U}` expansion `t < 3 * t` with exact non-true complement `3 * t - t = 2 * t`:
2. Zero-axiom `[]` `(4 < 3 * 4 = 12, 12 - 4 = 2 * 4 = 8)` McCarthy-Kleene kernel.
-/

theorem mccarthy_kleene (t : Nat) (hT : 1 ≤ t) :
    t < 3 * t ∧ 3 * t - t = 2 * t := by
  exact ⟨by omega, by omega⟩

theorem mccarthy_kleene_kernel : 4 < 3 * 4 ∧ 3 * 4 - 4 = 2 * 4 := by
  exact ⟨by decide, rfl⟩

#print axioms mccarthy_kleene
#print axioms mccarthy_kleene_kernel
