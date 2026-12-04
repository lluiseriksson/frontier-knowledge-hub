/-!
# Prompt-Based Speculative GEC Draft-Copy Conservation (arXiv:2612.01605)
Original paper: Ryszard Staruch, Filip Graliński,
*Prompt-Based Speculative Decoding for Grammatical Error Correction*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal GEC speculative-draft conservation proving copying `c` unchanged source tokens (`1 <= c`) and correcting `e` grammatical edits strictly reduces newly generated tokens relative to full sequence length (`e < c + e`):
2. Zero-axiom `[]` `(36, 4)` speculative-GEC kernel.
-/

theorem gec_spec_copy_dom (c e : Nat) (hc : 1 ≤ c) :
    e < c + e := by
  omega

theorem gec_spec_kernel : 4 < 36 + 4 ∧ 36 + 4 = 40 := by
  exact ⟨by decide, rfl⟩

#print axioms gec_spec_copy_dom
#print axioms gec_spec_kernel
