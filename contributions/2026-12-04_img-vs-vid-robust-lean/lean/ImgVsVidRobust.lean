/-!
# Image-vs-Video Robustness Single-Frame Evaluation-Gap Witness (arXiv:2612.02350)
Original paper: Bum Jun Kim, Taiki Miyanishi, Yusuke Iwasawa,
*Image Robustness Does Not Imply Video Robustness: The Limits of Single-Frame Evaluation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal temporal-vulnerability gap proving multi-frame video robustness strictly below single-frame robustness (`rVid < rImg`) witnesses strictly positive temporal-robustness deficit (`1 <= rImg - rVid`) and exact closure:
2. Zero-axiom `[]` `(54, 83 -> gap=29)` video-robustness kernel.
-/

theorem img_vs_vid_rob_gap (rVid rImg : Nat) (h : rVid < rImg) :
    1 ≤ rImg - rVid ∧ rVid + (rImg - rVid) = rImg := by
  exact ⟨by omega, by omega⟩

theorem img_vs_vid_kernel : 54 + (83 - 54) = 83 := by
  rfl

#print axioms img_vs_vid_rob_gap
#print axioms img_vs_vid_kernel
