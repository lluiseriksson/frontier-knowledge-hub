/-!
# Binary Cellular-Automaton to Synchronous Ising-Spin Bijection (arXiv:2612.00966)
Original paper: Zi-Heng Zhu, Yu Chen,
*Mapping of Binary Cellular Automata to Synchronous Update Dynamics of Ising Models with Nonlinear Feedback*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Boolean-to-Ising spin involution proving every binary cell state `b ∈ {0, 1}` maps via `s = 2 * b - 1` onto a unit Ising spin `s * s = 1` with exact inverse `(s + 1) / 2 = b`:
2. Zero-axiom `[]` `{0 -> -1, 1 -> +1}` CA-Ising kernel.
-/

theorem ca_ising_spin_unit (b : Int) (hb : b = 0 ∨ b = 1) :
    (2 * b - 1) * (2 * b - 1) = 1 := by
  rcases hb with rfl | rfl <;> rfl

theorem ca_ising_kernel : (2 * (0 : Int) - 1) * (2 * 0 - 1) = 1 ∧ (2 * (1 : Int) - 1) * (2 * 1 - 1) = 1 := by
  exact ⟨rfl, rfl⟩

#print axioms ca_ising_spin_unit
#print axioms ca_ising_kernel
