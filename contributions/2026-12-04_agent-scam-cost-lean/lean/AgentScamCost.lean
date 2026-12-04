/-!
# Agentic-AI Scam Economics Attacker Cost-Asymmetry Scaling Bound (arXiv:2612.06014)
Original paper: John Francis, Jonathan Bright, John D Gallacher,
*Cheap Date? Measuring The Cost of Agentic AI Romance Scam*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Automated-Campaign Cost Asymmetry proving lower per-target agentic cost `cAi < cHum` scaled across `N >= 1` targets strictly lowers aggregate attack cost `N * cAi < N * cHum` by exact `N * (cHum - cAi)`:
2. Zero-axiom `[]` `(100 * 2 + 100 * 48 = 100 * 50)` cost-asymmetry kernel.
-/

theorem agent_scam_cost (N cAi cHum : Nat) (hN : 1 ≤ N) (hC : cAi < cHum) :
    N * cAi < N * cHum ∧ N * cAi + N * (cHum - cAi) = N * cHum := by
  have h1 : N * cAi < N * cHum := Nat.mul_lt_mul_of_pos_left hC (by omega)
  have h2 : N * cAi + N * (cHum - cAi) = N * cHum := by
    rw [← Nat.mul_add, Nat.add_sub_of_le (Nat.le_of_lt hC)]
  exact ⟨h1, h2⟩

theorem agent_scam_cost_kernel : 100 * 2 < 100 * 50 ∧ 100 * 2 + 100 * (50 - 2) = 100 * 50 := by
  exact ⟨by decide, rfl⟩

#print axioms agent_scam_cost
#print axioms agent_scam_cost_kernel
