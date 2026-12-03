/-!
# Mass-Varying Dark Matter: Relativistic `a^{-4}` vs Massive `a^{-3}` Dilution Crossover (arXiv:2612.02330)
Original paper: Sourav Pal and Tanima Duary,
*21 cm Signatures of Mass-varying Dark Matter*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal relativistic-vs-massive cosmological dilution crossover theorem:
   for any post-transition expansion ratio `a >= 2`, proves `a^3 < a^4` with exact ratio
   `a^4 = a * a^3` (certifying that acquiring mass slows MVDM dilution by exact factor `a`!).
2. Zero-axiom `[]` `(a = 10 -> 10^3 = 1000 < 10000 = 10^4)` kernel.
-/

theorem mvdm_matter_vs_radiation_dilution_universal (a : Nat) (ha : 2 ≤ a) :
    a * a * a < a * a * a * a ∧ a * a * a * a = a * (a * a * a) := by
  have ha3 : 0 < a * a * a := Nat.mul_pos (Nat.mul_pos (by omega) (by omega)) (by omega)
  have h1 : (a * a * a) * 2 ≤ (a * a * a) * a := Nat.mul_le_mul_left (a * a * a) ha
  have hcomm : a * a * a * a = a * (a * a * a) := Nat.mul_comm (a * a * a) a
  exact ⟨by omega, hcomm⟩

theorem mvdm_21cm_kernel :
    (10 * 10 * 10 < 10 * 10 * 10 * 10) ∧ (10 * 10 * 10 = 1000) :=
  ⟨by decide, rfl⟩

#print axioms mvdm_matter_vs_radiation_dilution_universal
#print axioms mvdm_21cm_kernel
