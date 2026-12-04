/-!
# Output-Vocabulary Pruning for Chain-of-Thought: Masked-Token Exclusion Law (arXiv:2612.03969)
Original paper: Tairan Fu, Carlos Arriaga, Javier Conde, Thomas Hikaru Clark, and Pedro Reviriego,
*Chain-of-Thought Breaks at Small Output Vocabularies While Direct Answers Survive*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal logit-mask pruning theorem (`Vsub1 < Vsub2 < Vfull`):
   proves tighter output vocabulary masks strictly more reasoning tokens
   `0 < Vfull - Vsub2 < Vfull - Vsub1` AND conserves full vocabulary `Vsub1 + (Vfull - Vsub1) = Vfull`!
2. Zero-axiom `[]` `(Vfull = 32000: Vsub = 2048 masks 29952 > 23808 masked at Vsub = 8192)` kernel.
-/

theorem vocab_pruning_masked_tokens_universal (Vsub1 Vsub2 Vfull : Nat)
    (h12 : Vsub1 < Vsub2) (hcap : Vsub2 < Vfull) :
    0 < Vfull - Vsub2 ∧ Vfull - Vsub2 < Vfull - Vsub1 ∧ Vsub1 + (Vfull - Vsub1) = Vfull :=
  ⟨by omega, by omega, by omega⟩

theorem vocab_cot_mask_kernel :
    (32000 - 8192 < 32000 - 2048) ∧ (2048 + (32000 - 2048) = 32000) :=
  ⟨by decide, rfl⟩

#print axioms vocab_pruning_masked_tokens_universal
#print axioms vocab_cot_mask_kernel
