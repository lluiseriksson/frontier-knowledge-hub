/-!
# Software-Engineering Causal-Loop Diagram Signed Feedback-Polarity Algebra (arXiv:2612.01884)
Original paper: Thiago Felippe Neitzke Lahass, Júlia de Souza Borges, Amanda B. Apolinário, Paulo Sérgio dos Santos Júnior, Monalessa P. Barcellos,
*A Causal Loop Diagram supporting tool to bridge System Thinking and Software Engineering*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal system-dynamics polarity closure proving composing any two signed causal edges `s1, s2 ∈ {-1, +1}` yields a well-defined loop polarity `s1 * s2 ∈ {-1, +1}` with `(s1 * s2) * (s1 * s2) = 1` on `Int`:
2. Zero-axiom `[]` `(-1)*(-1) = +1` (reinforcing) & `(-1)*(+1) = -1` (balancing) CLD kernel.
-/

theorem cld_loop_polarity_closure (s1 s2 : Int)
    (h1 : s1 = 1 ∨ s1 = -1) (h2 : s2 = 1 ∨ s2 = -1) :
    (s1 * s2 = 1 ∨ s1 * s2 = -1) ∧ (s1 * s2) * (s1 * s2) = 1 := by
  rcases h1 with rfl | rfl <;> rcases h2 with rfl | rfl <;> exact ⟨by decide, rfl⟩

theorem cld_polarity_kernel : (-1 : Int) * (-1) = 1 ∧ (-1 : Int) * 1 = -1 := by
  exact ⟨rfl, rfl⟩

#print axioms cld_loop_polarity_closure
#print axioms cld_polarity_kernel
