/-!
# Guara 0.8B Small-LM Weight-Memory Footprint Reduction (arXiv:2612.05680)
Original paper: Wandemberg Gibaut, Pedro Augusto Luiz,
*Guará 0.8B: A Small Language Model for Brazilian Contexts*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Compact-Model VRAM Savings proving smaller parameter scale `pSmall < pLarge` at identical quantization width `b >= 1` bytes/param strictly reduces memory footprint `pSmall * b < pLarge * b`:
2. Zero-axiom `[]` `(8 * 2 < 80 * 2)` Guara-0.8B kernel.
-/

theorem guara_08b_pt (pSmall pLarge b : Nat) (hP : pSmall < pLarge) (hB : 1 ≤ b) :
    pSmall * b < pLarge * b := by
  exact Nat.mul_lt_mul_of_pos_right hP (by omega)

theorem guara_08b_pt_kernel : 8 * 2 < 80 * 2 ∧ 16 < 160 := by
  exact ⟨by decide, by decide⟩

#print axioms guara_08b_pt
#print axioms guara_08b_pt_kernel
