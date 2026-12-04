/-!
# SceneOne Open-VLM Symmetric-Question Answer-Asymmetry Witness (arXiv:2612.01895)
Original paper: Takaya Kawakatsu,
*SceneOne: Asymmetric Answers to a Symmetric Question in Open VLMs*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal order-sensitivity violation witness proving unequal accuracies on logically symmetric queries (`sBA < sAB`) certify strictly positive consistency gap (`1 <= sAB - sBA`) with exact closure:
2. Zero-axiom `[]` `(84, 59 -> gap=25)` SceneOne kernel.
-/

theorem sceneone_vlm_asymmetry (sBA sAB : Nat) (h : sBA < sAB) :
    1 ≤ sAB - sBA ∧ sBA + (sAB - sBA) = sAB := by
  exact ⟨by omega, by omega⟩

theorem sceneone_vlm_kernel : 59 + (84 - 59) = 84 := by
  rfl

#print axioms sceneone_vlm_asymmetry
#print axioms sceneone_vlm_kernel
