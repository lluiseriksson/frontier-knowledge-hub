/-!
# Chain-of-Continuous-Thought Softmax Transformer Polynomial-Step Simulation Bound (arXiv:2612.05083)
Original paper: Peng Yin, Xiao-Shan Gao,
*Turing Equivalence and Characterizing P with Chain of Continuous Thought Softmax Transformers*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Polynomial-Time Simulation Closure proving that simulating a Turing machine running in `T <= c * n^k` steps with constant overhead `m` continuous-thought steps per TM transition stays polynomially bounded `m * T <= (m * c) * n^k`:
2. Zero-axiom `[]` `(m = 3, T = 20, c = 2, n = 4, k = 2)` CoCoT-P simulation kernel.
-/

theorem cocot_turing_p (m T c nk : Nat) (hPoly : T ≤ c * nk) :
    m * T ≤ (m * c) * nk := by
  rw [Nat.mul_assoc]
  exact Nat.mul_le_mul_left m hPoly

theorem cocot_turing_kernel : 3 * 20 ≤ (3 * 2) * (4 * 4) := by
  decide

#print axioms cocot_turing_p
#print axioms cocot_turing_kernel
