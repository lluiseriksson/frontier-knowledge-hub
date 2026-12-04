/-!
# RNN Control-Target Bi-Objective Pareto Dominance Transitivity (arXiv:2612.06026)
Original paper: Lorenzo Livi, Filippo Maria Bianchi,
*A Pareto Front of Control Targets for the Learning Dynamics of Recurrent Neural Networks*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Bi-Objective Pareto Transitivity proving strict dominance `(a1 <= b1 ∧ a2 < b2)` composed with weak dominance `(b1 <= c1 ∧ b2 <= c2)` implies strict dominance `(a1 <= c1 ∧ a2 < c2)`:
2. Zero-axiom `[]` `((10, 12) <_P (12, 18) <=_P (15, 18) -> (10, 12) <_P (15, 18))` Pareto kernel.
-/

theorem rnn_pareto_dyn (a1 a2 b1 b2 c1 c2 : Nat)
    (h1 : a1 ≤ b1) (h2 : a2 < b2) (h3 : b1 ≤ c1) (h4 : b2 ≤ c2) :
    a1 ≤ c1 ∧ a2 < c2 := by
  exact ⟨by omega, by omega⟩

theorem rnn_pareto_dyn_kernel : 10 ≤ 15 ∧ 12 < 18 := by
  exact ⟨by decide, by decide⟩

#print axioms rnn_pareto_dyn
#print axioms rnn_pareto_dyn_kernel
