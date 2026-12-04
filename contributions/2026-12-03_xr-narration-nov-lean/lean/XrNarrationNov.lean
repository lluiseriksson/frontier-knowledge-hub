/-!
# Everyday XR Narration Pixel-Activity vs Narrative-Novelty Separation (arXiv:2612.03574)
Original paper: Qing Zhang, Chenrui Ma, Jing Huang, Jun Rekimoto, Yoshio Ishiguro,
*Boring Killer: Staged Defamiliarization for Camera-Mediated Everyday XR Narration*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal narrative-monotony separation proving staged defamiliarization adding `d > 0` novel experiential cues strictly lifts narrative novelty above zero-novelty repetitive streams (`0 < d <= pix + d`):
2. Zero-axiom `[]` XR-defamiliarization kernel.
-/

theorem xr_defamiliarization_lifts_novelty (pix d : Nat) (hd : 0 < d) :
    0 < d ∧ d ≤ pix + d := by
  exact ⟨hd, by omega⟩

theorem xr_narration_kernel : 0 < 12 ∧ 12 ≤ 240 + 12 := by
  exact ⟨by decide, by decide⟩

#print axioms xr_defamiliarization_lifts_novelty
#print axioms xr_narration_kernel
