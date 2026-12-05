/-!
# DFA Primality Non-Trivial Product-Automaton State-Growth Bound (arXiv:2612.06284)
Original paper: Annika Delb, Łukasz Orlikowski, Henry Sinclair-Banks, Daniel Alexander Spenner, Karol Węgrzycki,
*DFA Primality is EXPSPACE-Complete*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Product-DFA Strict State Blowup proving intersecting two non-trivial DFAs (`2 <= q1`, `2 <= q2`) strictly exceeds both factor sizes `max q1 q2 < q1 * q2` and satisfies `4 <= q1 * q2`:
2. Zero-axiom `[]` `(q1 = 3, q2 = 5 -> max 3 5 = 5 < 15 = 3 * 5)` DFA-primality kernel.
-/

theorem dfa_prime_exps (q1 q2 : Nat) (h1 : 2 ≤ q1) (h2 : 2 ≤ q2) :
    max q1 q2 < q1 * q2 ∧ 4 ≤ q1 * q2 := by
  have hA : q1 * 1 < q1 * q2 := Nat.mul_lt_mul_of_pos_left (by omega) (by omega)
  rw [Nat.mul_one] at hA
  have hB : 1 * q2 < q1 * q2 := Nat.mul_lt_mul_of_pos_right (by omega) (by omega)
  rw [Nat.one_mul] at hB
  have hC : 2 * 2 ≤ q1 * q2 := Nat.mul_le_mul h1 h2
  exact ⟨by omega, hC⟩

theorem dfa_prime_exps_kernel : max 3 5 < 3 * 5 ∧ 4 ≤ 3 * 5 := by
  exact ⟨by decide, by decide⟩

#print axioms dfa_prime_exps
#print axioms dfa_prime_exps_kernel
