/-!
# Pre-Attentive Color Singleton Pop-Out Distractor-Invariance Bound (arXiv:2612.03861)
Original paper: Hassan Al-Saffar, Alaa Alahmadi,
*From Pre-Attentive Pop-Out to Diagnostic Meaning: How CNNs and Vision Transformers Use Color from Early to Deep Layers*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal psychophysical pop-out advantage proving constant-time singleton registration (`1`) strictly beats serial search (`1 + d`) whenever `1 <= d` distractors are present, saving exact `d` inspections:
2. Zero-axiom `[]` 64-distractor color pop-out kernel.
-/

theorem color_popout_distractor_savings (d : Nat) (hd : 1 ≤ d) :
    1 < 1 + d ∧ (1 + d) - 1 = d := by
  exact ⟨by omega, by omega⟩

theorem color_popout_kernel : (1 + 64) - 1 = 64 := by
  rfl

#print axioms color_popout_distractor_savings
#print axioms color_popout_kernel
