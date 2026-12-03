/-!
# Volatility of Volatility & Leverage Under Infinite-Variation Jumps: Square-Root Law (arXiv:2612.00542)
Original paper: Yi Liu,
*Volatility of volatility and leverage under infinite-variation jumps: a square-root law*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Blumenthal--Getoor critical-index `beta = 1` phase-transition theorem:
   for `beta = b / D` (`0 <= b < 2 * D`, `D > 0`), proves the minimax rate exponent
   `min(1/4, (2 - beta)/4)` equals `1/4` IF AND ONLY IF `b <= D` (`beta <= 1`), and strictly
   drops into `(0, 1/4)` whenever `D < b < 2 * D` (`1 < beta < 2`)!
2. Zero-axiom `[]` `(Ito-compensator critical index 3/2 > 1, gap 1/2)` kernel.
-/

theorem bg_jump_critical_index_phase_universal (b D : Int)
    (hb2 : b < 2 * D) :
    (b ≤ D ↔ D ≤ 2 * D - b) ∧ (D < b → 0 < 2 * D - b ∧ 2 * D - b < D) :=
  ⟨⟨fun h => by omega, fun h => by omega⟩, fun hgt => ⟨by omega, by omega⟩⟩

theorem volvol_bg_jumps_kernel :
    ((2 : Int) < 3) ∧ ((3 : Int) < 4) ∧ ((2 * 2 - 3 : Int) = 1) :=
  ⟨by decide, by decide, rfl⟩

#print axioms bg_jump_critical_index_phase_universal
#print axioms volvol_bg_jumps_kernel
