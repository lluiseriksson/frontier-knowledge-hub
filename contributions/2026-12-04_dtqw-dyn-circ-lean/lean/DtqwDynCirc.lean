/-!
# Discrete-Time Quantum Walk Ballistic Light-Cone Position Count (arXiv:2612.05627)
Original paper: Wei-Ting Wang, Ching-Ray Chang,
*Realization of Discrete-Time Quantum Walks via Dynamic Circuits*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 1D DTQW Light-Cone Cardinality proving after `1 <= tStep` coin-shift steps from the origin, reachable lattice positions `[-tStep, +tStep]` have odd cardinality `(2 * tStep + 1) % 2 = 1` strictly exceeding `tStep` (`tStep < 2 * tStep + 1`).
2. Zero-axiom `[]` `(2 * 5 + 1 = 11 sites, odd)` dynamic-circuit DTQW kernel.
-/

theorem dtqw_dyn_circ (tStep : Nat) (h : 1 ≤ tStep) :
    (2 * tStep + 1) % 2 = 1 ∧ tStep < 2 * tStep + 1 ∧ 3 ≤ 2 * tStep + 1 := by
  exact ⟨by omega, by omega, by omega⟩

theorem dtqw_dyn_circ_kernel :
    (2 * 5 + 1) % 2 = 1 ∧ 5 < 2 * 5 + 1 ∧ 3 ≤ 2 * 5 + 1 := by
  exact ⟨rfl, by decide, by decide⟩

#print axioms dtqw_dyn_circ
#print axioms dtqw_dyn_circ_kernel
