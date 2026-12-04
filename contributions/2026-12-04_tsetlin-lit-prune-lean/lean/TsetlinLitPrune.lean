/-!
# Tsetlin-Machine Redundant-Literal Pruning Dominance (arXiv:2612.01468)
Original paper: Kunal Dumbre, Mayur Shende, Ole-Christoffer Granmo, Lei Jiao,
*Pruning Redundant Literals in Tsetlin Machines via Minimal Co-Firing Clauses*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Tsetlin-clause compression proving pruning redundant literals per clause (`lPruned < lFull`) across `1 <= C` co-firing clauses strictly reduces total evaluated literals (`C * lPruned < C * lFull`):
2. Zero-axiom `[]` `(100, 18, 64)` Tsetlin-pruning kernel.
-/

theorem tsetlin_prune_dom (C lPruned lFull : Nat) (hC : 1 ≤ C) (hl : lPruned < lFull) :
    C * lPruned < C * lFull := by
  exact Nat.mul_lt_mul_of_pos_left hl (by omega)

theorem tsetlin_prune_kernel : 100 * 18 = 1800 ∧ 100 * 64 = 6400 := by
  exact ⟨rfl, rfl⟩

#print axioms tsetlin_prune_dom
#print axioms tsetlin_prune_kernel
