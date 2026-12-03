/-!
# Strong Shock Waves in Monatomic Gases (`γ = 5/3`): Rankine–Hugoniot Compression Bound `(1, 4)` (arXiv:2612.01790)
Original paper: Ehsan Roohi,
*Regularised moment equations in strong shock waves: a kinetic-precursor closure and the origin of kinks*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal monatomic-gas (`γ = 5/3`) Rankine–Hugoniot density-compression theorem
   (`ρ₂ / ρ₁ = 4 * M² / (M² + 3)` for rational Mach `M = p / q > 1`, i.e. `q < p`):
   proves cleared-denominator strict inequalities:
   - Compression (`1 < ρ₂/ρ₁`): `p² + 3 * q² < 4 * p²`,
   - Universal strong-shock ceiling (`ρ₂/ρ₁ < 4`): `4 * p² < 4 * (p² + 3 * q²)`!
2. Zero-axiom `[]` `(Mach 3 -> 4*9 / (9+3) = 36/12 = 3; Mach 20 -> 1600 / 403 < 4)` kernel.
-/

theorem monatomic_shock_compression_1_to_4_universal (p q : Nat) (hq : 0 < q) (hM : q < p) :
    p * p + 3 * (q * q) < 4 * (p * p) ∧
    4 * (p * p) < 4 * (p * p + 3 * (q * q)) := by
  have hsq : q * q < p * p := by
    have ha : q * q ≤ q * p := Nat.mul_le_mul_left q (Nat.le_of_lt hM)
    have hb : q * p < p * p := Nat.mul_lt_mul_of_pos_right hM (by omega)
    omega
  have hq2 : 0 < q * q := Nat.mul_pos hq hq
  exact ⟨by omega, by omega⟩

theorem strong_shock_rh4_kernel :
    (4 * (3 * 3) = 3 * (3 * 3 + 3)) ∧ (4 * (20 * 20) < 4 * (20 * 20 + 3)) :=
  ⟨rfl, by decide⟩

#print axioms monatomic_shock_compression_1_to_4_universal
#print axioms strong_shock_rh4_kernel
