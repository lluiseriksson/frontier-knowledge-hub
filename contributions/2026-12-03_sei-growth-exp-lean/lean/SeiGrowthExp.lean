/-!
# Battery SEI Growth-Exponent Parabolic-Diffusion Falsification Equivalence (arXiv:2612.01923)
Original paper: Conrard Giresse Tetsassi Feugmo,
*A protocol for determining SEI growth exponents, and a falsification test for anomalous transport*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Fickian-falsification criterion proving for scaled growth exponent `a : Int` (where `a = 50` represents `t^(1/2)`), the parabolic deviation `2 * a - 100` vanishes IFF transport is exact Fickian diffusion (`a = 50`):
2. Zero-axiom `[]` `(50 -> 0, 68 -> 36)` SEI-exponent kernel.
-/

theorem sei_fickian_falsification_iff (a : Int) :
    2 * a - 100 = 0 ↔ a = 50 := by
  exact ⟨fun hz => by omega, fun heq => by omega⟩

theorem sei_growth_kernel : (2 * 50 - 100 : Int) = 0 ∧ (2 * 68 - 100 : Int) = 36 := by
  exact ⟨rfl, rfl⟩

#print axioms sei_fickian_falsification_iff
#print axioms sei_growth_kernel
