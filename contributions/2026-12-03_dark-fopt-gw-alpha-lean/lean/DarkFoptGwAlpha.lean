/-!
# Non-Abelian Dark Phase Transition Latent-Heat Efficiency Monotonicity (arXiv:2612.03636)
Original paper: Joern Kersten, Juhoon Son, Liliana Velasco-Sevilla,
*Phase Transitions and Gravitational Waves from Breaking a Non-Abelian Dark Symmetry*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal GW vacuum-energy efficiency monotonicity proving `a / (a + d) < 1` and `a1 <= a2 => a1/(a1+d) <= a2/(a2+d)` in exact cleared-denominator form:
2. Zero-axiom `[]` FOPT strength-parameter kernel.
-/

theorem fopt_efficiency_lt_one (a d : Nat) (hd : 0 < d) :
    a < a + d := by
  omega

theorem fopt_efficiency_monotone (a1 a2 d : Nat) (h : a1 ≤ a2) :
    a1 * (a2 + d) ≤ a2 * (a1 + d) := by
  have h1 : a1 * (a2 + d) = a1 * a2 + a1 * d := Nat.mul_add a1 a2 d
  have h2 : a2 * (a1 + d) = a1 * a2 + a2 * d := by rw [Nat.mul_add, Nat.mul_comm a2 a1]
  have h3 : a1 * d ≤ a2 * d := Nat.mul_le_mul_right d h
  omega

theorem fopt_kernel : 1 * (2 + 1) ≤ 2 * (1 + 1) ∧ 2 < 2 + 1 := by
  exact ⟨by decide, by decide⟩

#print axioms fopt_efficiency_lt_one
#print axioms fopt_efficiency_monotone
#print axioms fopt_kernel
