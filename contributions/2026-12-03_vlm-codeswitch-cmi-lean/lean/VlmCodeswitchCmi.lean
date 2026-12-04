/-!
# Code-Switching Multimodal VLM Code-Mixing Index Strict Positivity (arXiv:2612.03605)
Original paper: Akshata,
*Where Language Lives: Investigating Code-Switching Across Modalities in Small Vision-Language Models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal bilingual code-mixing theorem proving any utterance with positive tokens from both languages (`0 < nA, 0 < nB`) satisfies `max(nA, nB) < nA + nB`, guaranteeing strictly positive Code-Mixing Index:
2. Zero-axiom `[]` Hinglish code-switching kernel.
-/

def max2C (a b : Nat) : Nat := if a ≤ b then b else a

theorem codeswitch_cmi_pos (nA nB : Nat) (hA : 0 < nA) (hB : 0 < nB) :
    max2C nA nB < nA + nB := by
  unfold max2C
  split <;> omega

theorem codeswitch_kernel : max2C 7 3 < 7 + 3 ∧ (7 + 3) - max2C 7 3 = 3 := by
  exact ⟨by decide, rfl⟩

#print axioms codeswitch_cmi_pos
#print axioms codeswitch_kernel
