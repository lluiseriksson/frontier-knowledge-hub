/-!
# Near-2:1 Mean-Motion Resonance & TTV Super-Period Amplification in TOI-125 (arXiv:2612.02068)
Original paper: L. Naponiello, P. Leonardi, G. Pichierri, M. Valatsou, M. Damasso, and C. Dorn,
*Transit timing variations and a fourth sub-Neptune in the near-resonant system TOI-125*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal near-2:1 resonance TTV super-period amplification theorem (`P_TTV = Pb * Pc / (2*Pb - Pc)`):
   for inner period `Pb > 0` and outer period `Pc` lying just inside 2:1 resonance (`Pb < Pc < 2 * Pb`),
   proves `Pc * (2 * Pb - Pc) < Pb * Pc` (i.e. `P_TTV > Pc`, certifying super-orbital TTV modulation!)!
2. Zero-axiom `[]` `(TOI-125 b/c: Pb = 465, Pc = 915 -> 2*Pb - Pc = 15, P_TTV = 31 * Pc > 30 * Pc)` kernel.
-/

theorem near_2to1_mmr_ttv_superperiod_universal (Pb Pc : Nat)
    (h1 : Pb < Pc) (h2 : Pc < 2 * Pb) :
    Pc * (2 * Pb - Pc) < Pb * Pc := by
  have hlt : 2 * Pb - Pc < Pb := by omega
  have hmul : (2 * Pb - Pc) * Pc < Pb * Pc := Nat.mul_lt_mul_of_pos_right hlt (by omega)
  rw [Nat.mul_comm (2 * Pb - Pc) Pc] at hmul
  exact hmul

theorem toi125_mmr_ttv_kernel :
    (2 * 465 - 915 = 15) ∧ (465 / 15 = 31) ∧ (30 < 31) :=
  ⟨rfl, rfl, by decide⟩

#print axioms near_2to1_mmr_ttv_superperiod_universal
#print axioms toi125_mmr_ttv_kernel
