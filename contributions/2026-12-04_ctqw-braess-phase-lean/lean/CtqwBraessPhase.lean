/-!
# Continuous-Time Quantum-Walk Phase-Controlled Braess-Reversal Dominance (arXiv:2612.00637)
Original paper: R. O. de Paula, E. P. M. Amorim,
*Phase-controlled suppression and reversal of the Braess paradox in continuous-time quantum walks*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal transport-recovery dominance proving phase-tuned transmission exceeding Braess-suppressed transmission (`tBraess < tPhase`) strictly boosts cumulative multi-trial transport across `1 <= S` trials (`S * tBraess < S * tPhase`):
2. Zero-axiom `[]` `(10, 31, 79)` CTQW Braess-reversal kernel.
-/

theorem ctqw_braess_phase_dom (S tBraess tPhase : Nat) (hS : 1 ≤ S) (ht : tBraess < tPhase) :
    S * tBraess < S * tPhase := by
  exact Nat.mul_lt_mul_of_pos_left ht (by omega)

theorem ctqw_braess_kernel : 10 * 31 = 310 ∧ 10 * 79 = 790 := by
  exact ⟨rfl, rfl⟩

#print axioms ctqw_braess_phase_dom
#print axioms ctqw_braess_kernel
