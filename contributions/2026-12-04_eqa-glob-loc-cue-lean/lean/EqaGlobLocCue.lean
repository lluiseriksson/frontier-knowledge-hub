/-!
# EQA Global-Local Frame Selection Visual-Token Reduction (arXiv:2612.05580)
Original paper: Bart Verhoef, Gertjan Burghouts, Ronald Poppe,
*Selecting Meaningful Images: The Importance of Global and Local Visual Cues in EQA*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal EQA Frame-Pruning Token Bound proving selecting `kGlob + kLoc < nAll` informative frames at `tok >= 1` tokens per image strictly reduces VLM visual-token load `(kGlob + kLoc) * tok < nAll * tok`:
2. Zero-axiom `[]` `((4 + 3) * 256 < 20 * 256)` EQA selection kernel.
-/

theorem eqa_glob_loc_cue (kGlob kLoc nAll tok : Nat)
    (hSel : kGlob + kLoc < nAll) (hTok : 1 ≤ tok) :
    (kGlob + kLoc) * tok < nAll * tok := by
  exact Nat.mul_lt_mul_of_pos_right hSel (by omega)

theorem eqa_glob_loc_cue_kernel : (4 + 3) * 256 < 20 * 256 ∧ 1792 < 5120 := by
  exact ⟨by decide, by decide⟩

#print axioms eqa_glob_loc_cue
#print axioms eqa_glob_loc_cue_kernel
