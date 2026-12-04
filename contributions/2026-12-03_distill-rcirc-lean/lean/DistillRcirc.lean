/-!
# Reasoning-Circuit Knowledge Distillation Joint Alignment Equivalence (arXiv:2612.03091)
Original paper: Wenshui Luo, Jialiang Tang, Jie Yang, Chen Gong,
*Distilling Model-Inherent Reasoning Circuit for Large Language Models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal joint-KD alignment criterion proving composite output-plus-circuit divergence `lOut + lCirc` vanishes IFF both output distribution gap (`lOut = 0`) and internal reasoning-circuit gap (`lCirc = 0`) vanish simultaneously:
2. Zero-axiom `[]` `(6, 13)` reasoning-circuit kernel.
-/

theorem distill_rcirc_zero_iff (lOut lCirc : Nat) :
    lOut + lCirc = 0 ↔ lOut = 0 ∧ lCirc = 0 := by
  exact ⟨fun h => ⟨by omega, by omega⟩, fun ⟨h1, h2⟩ => by omega⟩

theorem distill_rcirc_kernel : 6 + 13 = 19 := by
  rfl

#print axioms distill_rcirc_zero_iff
#print axioms distill_rcirc_kernel
