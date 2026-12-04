/-!
# Question-Conditioned VLM Zooming Low-Res-Plus-Crop Compute Savings Bound (arXiv:2612.05322)
Original paper: Tan N. Do, Tu A. Nguyen, Lan V. Truong,
*Look Again, Then Trust: Question-Conditioned Zooming for Low-Resolution VLM Inference*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Selective-Zoom Compute Dominance proving encoding low-res overview `tLo` plus question-conditioned crop `tZoom` (`tLo + tZoom < tHi`) strictly cuts quadratic ViT attention `(tLo + tZoom) * (tLo + tZoom) < tHi * tHi`:
2. Zero-axiom `[]` `(tLo = 64, tZoom = 64, tHi = 1024)` question-conditioned zoom kernel.
-/

theorem qcond_zoom_vlm (tLo tZoom tHi : Nat) (hSave : tLo + tZoom < tHi) :
    (tLo + tZoom) * (tLo + tZoom) < tHi * tHi := by
  have h1 : (tLo + tZoom) * (tLo + tZoom) ≤ (tLo + tZoom) * tHi :=
    Nat.mul_le_mul_left (tLo + tZoom) (by omega)
  have h2 : (tLo + tZoom) * tHi < tHi * tHi :=
    Nat.mul_lt_mul_of_pos_right hSave (by omega)
  exact Nat.lt_of_le_of_lt h1 h2

theorem qcond_zoom_kernel : (64 + 64) * (64 + 64) < 1024 * 1024 := by
  decide

#print axioms qcond_zoom_vlm
#print axioms qcond_zoom_kernel
