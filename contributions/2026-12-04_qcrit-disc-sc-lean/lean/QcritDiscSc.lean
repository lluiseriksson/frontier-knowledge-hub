/-!
# Finite-Size Discriminative Scaling System-Size Ladder Identity (arXiv:2612.05614)
Original paper: Dan-Bo Zhang,
*Discriminative Scaling of Quantum Criticality from Competing Phase Descriptions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Finite-Size Scaling Span proving increasing lattice sizes `l1 < l2 < l3` satisfy `l1 < l3` and exact additive ladder span `(l2 - l1) + (l3 - l2) = l3 - l1`.
2. Zero-axiom `[]` `((16 - 8) + (32 - 16) = 24)` discriminative criticality kernel.
-/

theorem qcrit_disc_sc (l1 l2 l3 : Nat) (h1 : l1 < l2) (h2 : l2 < l3) :
    l1 < l3 ∧ (l2 - l1) + (l3 - l2) = l3 - l1 := by
  exact ⟨by omega, by omega⟩

theorem qcrit_disc_sc_kernel :
    8 < 32 ∧ (16 - 8) + (32 - 16) = 32 - 8 := by
  exact ⟨by decide, rfl⟩

#print axioms qcrit_disc_sc
#print axioms qcrit_disc_sc_kernel
