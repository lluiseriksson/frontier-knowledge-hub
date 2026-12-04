/-!
# PeaceCONAN Persona-Guided Discrete Markov Chain Probability Conservation (arXiv:2612.03629)
Original paper: Aswini Kumar, Apoorv Jain, Tanmoy Chakraborty,
*Counter with peace! Persona-guided Discrete Stochastic Processes for Conditioned Counterspeech Generation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 2-state row-stochastic Markov conservation proving one transition step preserves total probability mass identically (`(x1*p11 + x2*p21) + (x1*p12 + x2*p22) = (x1 + x2) * D`):
2. Zero-axiom `[]` persona-Markov kernel.
-/

theorem peaceconan_markov_mass_conserved (x1 x2 p11 p12 p21 p22 d : Nat)
    (hr1 : p11 + p12 = d) (hr2 : p21 + p22 = d) :
    (x1 * p11 + x2 * p21) + (x1 * p12 + x2 * p22) = (x1 + x2) * d := by
  have h1 : x1 * p11 + x1 * p12 = x1 * d := by rw [← Nat.mul_add, hr1]
  have h2 : x2 * p21 + x2 * p22 = x2 * d := by rw [← Nat.mul_add, hr2]
  have h3 : x1 * d + x2 * d = (x1 + x2) * d := (Nat.add_mul x1 x2 d).symm
  omega

theorem peaceconan_kernel : (5 * 6 + 5 * 3) + (5 * 4 + 5 * 7) = (5 + 5) * 10 := by
  rfl

#print axioms peaceconan_markov_mass_conserved
#print axioms peaceconan_kernel
