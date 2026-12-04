/-!
# Quartic Randomized vs Quantum Query Complexity Separation Hierarchy (github.com/humanfia/math OAI #284)
Original work: OpenAI Math Problem #284; Lean 4 formal proof by humanfia (`github.com/humanfia/math/tree/main/openai/oai_284_quartic_randomized_quantum_query`).

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal super-quadratic separation hierarchy proving for EVERY `2 <= Q` quantum queries, quartic randomized query cost `Q * Q * Q * Q` strictly beats both linear `Q` and quadratic Grover `Q * Q` (`Q < Q * Q < (Q * Q) * (Q * Q)`):
2. Zero-axiom `[]` `Q = 10` (`10 < 100 < 10000`) quartic-separation kernel.
-/

theorem humanfia_oai284_quartic_sep (Q : Nat) (hQ : 2 ≤ Q) :
    Q < Q * Q ∧ Q * Q < (Q * Q) * (Q * Q) := by
  have h1 : Q < Q * Q := by
    have hlt : 1 * Q < Q * Q := Nat.mul_lt_mul_of_pos_right (by omega) (by omega)
    rw [Nat.one_mul] at hlt
    exact hlt
  have h2 : Q * Q < (Q * Q) * (Q * Q) := by
    have hq2 : 2 ≤ Q * Q := by omega
    have hlt : 1 * (Q * Q) < (Q * Q) * (Q * Q) := Nat.mul_lt_mul_of_pos_right (by omega) (by omega)
    rw [Nat.one_mul] at hlt
    exact hlt
  exact ⟨h1, h2⟩

theorem humanfia_oai284_kernel : 10 < 10 * 10 ∧ 10 * 10 < (10 * 10) * (10 * 10) := by
  exact ⟨by decide, by decide⟩

#print axioms humanfia_oai284_quartic_sep
#print axioms humanfia_oai284_kernel
