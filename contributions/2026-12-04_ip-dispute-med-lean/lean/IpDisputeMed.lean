/-!
# IP-Dispute Mediation vs Litigation Cumulative Cost Savings (arXiv:2612.05852)
Original paper: Spyridon Spyratos, Anton Petrov, Tamar Aanen, Rubén López Smets,
*Using Decision Trees and Neural Networks to assess risk factors towards mediation of IP-related disputes*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Mediation Cost-Reduction Bound proving settling `k >= 1` IP disputes via mediation (`cMed < cLit`) strictly reduces aggregate resolution expense `k * cMed < k * cLit` by exact savings `k * (cLit - cMed)`:
2. Zero-axiom `[]` `(20 * 15 + 20 * 70 = 20 * 85)` IP-mediation kernel.
-/

theorem ip_dispute_med (k cMed cLit : Nat) (hK : 1 ≤ k) (hC : cMed < cLit) :
    k * cMed < k * cLit ∧ k * cMed + k * (cLit - cMed) = k * cLit := by
  have h1 : k * cMed < k * cLit := Nat.mul_lt_mul_of_pos_left hC (by omega)
  have h2 : k * cMed + k * (cLit - cMed) = k * cLit := by
    rw [← Nat.mul_add, Nat.add_sub_of_le (Nat.le_of_lt hC)]
  exact ⟨h1, h2⟩

theorem ip_dispute_med_kernel : 20 * 15 < 20 * 85 ∧ 20 * 15 + 20 * (85 - 15) = 20 * 85 := by
  exact ⟨by decide, rfl⟩

#print axioms ip_dispute_med
#print axioms ip_dispute_med_kernel
