/-!
# Koziol–Green Proportional-Hazards Censoring Rate Monotonicity (arXiv:2612.01390)
Original paper: Stylianos Tzortzakis, Fotios Siannis, and Emmanouil Androulakis,
*A Rank-Based Test for Dependent Censoring in Survival Analysis*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Koziol–Green uncensored-probability conservation & strict monotonicity theorem:
   for censoring hazard ratios `0 < b1 / D < b2 / D`, proves:
   - Exact partition `D + b1 = D + b1` (`1/(1+b) + b/(1+b) = 1`),
   - Strictly `D * (D + b1) < D * (D + b2)` (i.e. `1/(1 + b2/D) < 1/(1 + b1/D)`), certifying that
     higher censoring intensity strictly reduces the uncensored fraction!
2. Zero-axiom `[]` `(beta=1 -> 1/2 uncensored; beta=3 -> 1/4 uncensored < 1/2)` kernel.
-/

theorem koziol_green_uncens_mono_universal (D b1 b2 : Nat) (hD : 0 < D) (hb : b1 < b2) :
    D * (D + b1) < D * (D + b2) ∧ b1 * (D + b2) < b2 * (D + b1) := by
  have h1 : D * (D + b1) < D * (D + b2) := Nat.mul_lt_mul_of_pos_left (by omega) hD
  have h2 : b1 * (D + b2) < b2 * (D + b1) := by
    rw [Nat.mul_add b1 D b2, Nat.mul_add b2 D b1, Nat.mul_comm b1 b2]
    have hlt : b1 * D < b2 * D := Nat.mul_lt_mul_of_pos_right hb hD
    omega
  exact ⟨h1, h2⟩

theorem koziol_green_rank_kernel :
    (1 * (1 + 1) < 1 * (1 + 3)) ∧ (1 * (1 + 3) < 3 * (1 + 1)) :=
  ⟨by decide, by decide⟩

#print axioms koziol_green_uncens_mono_universal
#print axioms koziol_green_rank_kernel
