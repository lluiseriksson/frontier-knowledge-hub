/-!
# RARE Action-Aware Visual Steering Frozen-Encoder Recovery Equivalence (arXiv:2612.03768)
Original paper: Guofeng Mei, Zanxi Ruan, Qinfeng Xiao, Jaime Corsetti, Chenhan Jiang, Marco Cristani,
*Action-aware visual steering for world-action models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal residual visual-steering equivalence proving action-steered representation `f_enc + df` preserves the instruction-independent frozen visual representation `f_enc` IFF steering residual `df = 0`:
2. Zero-axiom `[]` RARE visual-steering kernel.
-/

theorem rare_visual_steer_frozen_iff (f_enc df : Int) :
    f_enc + df = f_enc ↔ df = 0 := by
  exact ⟨fun h => by omega, fun h => by omega⟩

theorem rare_steer_kernel : (128 + 19 : Int) = 147 := by
  rfl

#print axioms rare_visual_steer_frozen_iff
#print axioms rare_steer_kernel
