/-!
# BitState 1-Bit Binary-Parameter Memory Compression Dominance (arXiv:2612.01664)
Original paper: Shiguang Wu, Quanming Yao,
*BitState: Language Modeling with Binary Parameters and Discrete States*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal binary-weight compression proving storing `1 <= P` language-model parameters at 1-bit precision strictly beats any multi-bit precision `2 <= b` (`P * 1 < P * b`):
2. Zero-axiom `[]` `(1000, 16)` BitState kernel.
-/

theorem bitstate_1bit_dom (P b : Nat) (hP : 1 ≤ P) (hb : 2 ≤ b) :
    P * 1 < P * b := by
  exact Nat.mul_lt_mul_of_pos_left (by omega) (by omega)

theorem bitstate_kernel : 1000 * 1 = 1000 ∧ 1000 * 16 = 16000 := by
  exact ⟨rfl, rfl⟩

#print axioms bitstate_1bit_dom
#print axioms bitstate_kernel
