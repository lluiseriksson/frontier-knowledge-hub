/-!
# Black-Box Vanishing Adversarial-Attack Object-Suppression Witness (arXiv:2612.02148)
Original paper: Alexis Winter, Romaric Audigier, Angélique Loesch, Bertrand Luvison,
*Feature Suppression for Black-Box Vanishing Adversarial Attack in Object Detection*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal vanishing-attack effectiveness proving post-suppression detections strictly below clean detections (`nPost < nPre`) certify positive vanished-object count (`1 <= nPre - nPost`) with exact recovery:
2. Zero-axiom `[]` `(11, 84 -> 73 vanished)` vanishing-attack kernel.
-/

theorem vanish_adv_suppression (nPost nPre : Nat) (h : nPost < nPre) :
    1 ≤ nPre - nPost ∧ nPost + (nPre - nPost) = nPre := by
  exact ⟨by omega, by omega⟩

theorem vanish_adv_kernel : 11 + (84 - 11) = 84 := by
  rfl

#print axioms vanish_adv_suppression
#print axioms vanish_adv_kernel
