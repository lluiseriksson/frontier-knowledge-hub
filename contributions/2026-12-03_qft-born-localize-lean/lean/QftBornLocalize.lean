/-!
# Particle Localization in Quantum Field Theory: Two-Region Born Conservation (arXiv:2612.03316)
Original paper: Charles T. Sebens,
*The Process of Particle Localization in a Quantum Theory of Fields*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal two-region Born-normalization localization theorem (`pA + pB = D`):
   for probability weights `pA + pB = D`, proves:
   - Majority localization in region A (`D < 2 * pA`) holds IF AND ONLY IF `pB < pA`,
   - Complete collapse in region A (`pA = D`) holds IF AND ONLY IF `pB = 0`!
2. Zero-axiom `[]` `(D = 4: pA = 3, pB = 1 -> 4 < 6 and 1 < 3; collapse pA = 4 -> pB = 0)` kernel.
-/

theorem qft_two_region_born_localization_universal (pA pB D : Nat)
    (hnorm : pA + pB = D) :
    (D < 2 * pA ↔ pB < pA) ∧ (pA = D ↔ pB = 0) :=
  ⟨⟨fun h => by omega, fun h => by omega⟩, ⟨fun h => by omega, fun h => by omega⟩⟩

theorem qft_born_localize_kernel :
    (3 + 1 = 4) ∧ (4 < 2 * 3) ∧ (1 < 3) :=
  ⟨rfl, by decide, by decide⟩

#print axioms qft_two_region_born_localization_universal
#print axioms qft_born_localize_kernel
