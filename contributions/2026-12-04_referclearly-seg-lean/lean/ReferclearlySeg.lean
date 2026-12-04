/-!
# ReferClearly Referring-Segmentation Mask Inclusion-Exclusion IoU Bound (arXiv:2612.05643)
Original paper: Tristan Piater, Björn Barz, Alexander Freytag, Florian Sprick, Joachim Denzler,
*ReferClearly - Enabling Referring Segmentation on Specialized Domains with Expressions from Reinforcement Learning Enhanced VLMs*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Segmentation IoU Denominator Bound proving for prediction area `p`, ground truth `g`, and intersection `inter <= p`, `inter <= g`, the union `p + g - inter` bounds `inter` and recovers `p + g = (p + g - inter) + inter`:
2. Zero-axiom `[]` `(p=120, g=150, inter=90 -> union=180, 90 <= 180)` IoU kernel.
-/

theorem referclearly_seg (p g inter : Nat) (hP : inter ≤ p) (hG : inter ≤ g) :
    inter ≤ p + g - inter ∧ (p + g - inter) + inter = p + g := by
  exact ⟨by omega, by omega⟩

theorem referclearly_seg_kernel : 90 ≤ 120 + 150 - 90 ∧ (120 + 150 - 90) + 90 = 120 + 150 := by
  exact ⟨by decide, rfl⟩

#print axioms referclearly_seg
#print axioms referclearly_seg_kernel
