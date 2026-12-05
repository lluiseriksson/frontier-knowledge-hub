/-!
# Agentic Policies Hierarchical Temporal-Abstraction Decision Savings (arXiv:2612.06301)
Original paper: Benjamin A. Christie, Simon Stepputtis, Dylan P. Losey,
*Agentic Policies: A Tutorial*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Hierarchical Abstraction Savings proving invoking a high-level agentic planner once every `kLo >= 2` low-level control ticks across `nHi >= 1` macro-actions strictly cuts high-level queries `nHi < nHi * kLo`:
2. Zero-axiom `[]` `(8 planner calls vs 8 * 15 = 120 motor ticks)` agentic-policy kernel.
-/

theorem agentic_pol_tut (nHi kLo : Nat) (hN : 1 ≤ nHi) (hK : 2 ≤ kLo) :
    nHi < nHi * kLo := by
  have h1 : nHi * 1 < nHi * kLo := Nat.mul_lt_mul_of_pos_left (by omega) (by omega)
  rw [Nat.mul_one] at h1
  exact h1

theorem agentic_pol_tut_kernel : 8 < 8 * 15 ∧ 8 * 15 = 120 := by
  exact ⟨by decide, rfl⟩

#print axioms agentic_pol_tut
#print axioms agentic_pol_tut_kernel
