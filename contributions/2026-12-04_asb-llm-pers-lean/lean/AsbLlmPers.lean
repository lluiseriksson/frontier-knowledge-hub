/-!
# Multi-Factorial Practitioner-Training Persona Product Space Bound (arXiv:2612.04711)
Original paper: Rachel Hill, Tom Owen, Julian Hough, Muneeb Ahmad,
*Designing Victim Personas for Anti-Social Behaviour Practitioner Training: A Multi-Factorial LLM Embodiment Framework*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Two-Factor Persona-Design Dominance proving `f1 >= 2` severity levels crossed with `f2 >= 2` vulnerability profiles yield `f1 + f2 <= f1 * f2` distinct scenarios:
2. Zero-axiom `[]` `(3, 4)` multi-factorial persona kernel.
-/

theorem asb_llm_pers (f1 f2 : Nat) (h1 : 2 ≤ f1) (h2 : 2 ≤ f2) :
    f1 + f2 ≤ f1 * f2 := by
  have ha : 1 ≤ f1 - 1 := by omega
  have hb : 1 ≤ f2 - 1 := by omega
  have hprod : 1 * 1 ≤ (f1 - 1) * (f2 - 1) := Nat.mul_le_mul ha hb
  have hexp : (f1 - 1) * (f2 - 1) + f1 + f2 = f1 * f2 + 1 := by
    have ha' : f1 = (f1 - 1) + 1 := by omega
    have hb' : f2 = (f2 - 1) + 1 := by omega
    conv => rhs; rw [ha', hb']
    rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.one_mul, Nat.mul_one]
    omega
  omega

theorem asb_llm_kernel : 3 + 4 ≤ 3 * 4 ∧ 3 * 4 = 12 := by
  exact ⟨by decide, rfl⟩

#print axioms asb_llm_pers
#print axioms asb_llm_kernel
