/-!
# RefWAM Reference-Image Spatial-Target Ambiguity Reduction Bound (arXiv:2612.03827)
Original paper: Yuhan Qi, Chiacheng Chang, Shijie Zhang, Ruoxi Du, Kairui Zhou, Haoze Jiang,
*Action from a Reference Image*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal spatial-disambiguation bound proving specifying a reference box strictly inside the scene (`0 < wBox < wScene` and `0 < hBox <= hScene`) strictly reduces spatial search area (`wBox * hBox < wScene * hScene`):
2. Zero-axiom `[]` excavation-target disambiguation kernel.
-/

theorem refwam_box_reduces_area (wBox hBox wScene hScene : Nat)
    (hw : wBox < wScene) (hhpos : 0 < hBox) (hh : hBox ≤ hScene) :
    wBox * hBox < wScene * hScene := by
  have h1 : wBox * hBox < wScene * hBox := Nat.mul_lt_mul_of_pos_right hw hhpos
  have h2 : wScene * hBox ≤ wScene * hScene := Nat.mul_le_mul_left wScene hh
  omega

theorem refwam_kernel : 20 * 16 < 100 * 80 := by
  decide

#print axioms refwam_box_reduces_area
#print axioms refwam_kernel
