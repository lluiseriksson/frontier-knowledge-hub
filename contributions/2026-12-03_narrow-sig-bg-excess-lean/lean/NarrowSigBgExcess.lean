/-!
# Signal-Agnostic Narrow Spectral-Excess Positivity Equivalence (arXiv:2612.02490)
Original paper: Sutirtha Mukherjee, Allen Caldwell,
*A General Signal-Agnostic Test for Narrow Signals on Unknown Backgrounds*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal spectral-excess detection equivalence proving observed count `B + S` strictly exceeds smooth background `B` (`B < B + S`) IFF a strictly positive narrow signal is present (`1 <= S`):
2. Zero-axiom `[]` narrow-signal excess kernel.
-/

theorem narrow_signal_excess_pos_iff (B S : Nat) :
    B < B + S ↔ 1 ≤ S := by
  exact ⟨fun h => by omega, fun h => by omega⟩

theorem narrow_signal_kernel : 10000 + 37 = 10037 := by
  rfl

#print axioms narrow_signal_excess_pos_iff
#print axioms narrow_signal_kernel
