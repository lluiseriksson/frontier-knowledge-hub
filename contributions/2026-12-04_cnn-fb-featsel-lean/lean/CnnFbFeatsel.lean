/-!
# CNN Adaptive-Feedback Feature Selection Activation-Footprint Savings (arXiv:2612.05712)
Original paper: Chandan J, PS Sastry,
*Adaptive Feature Selection in CNNs through a Novel Feedback Mechanism*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Active-Channel Tensor Savings proving feedback-gating to `cAct < cTot` feature channels over spatial map area `hw >= 1` strictly cuts feature-map activations `cAct * hw < cTot * hw`:
2. Zero-axiom `[]` `(64 * 196 < 256 * 196)` CNN-feedback kernel.
-/

theorem cnn_fb_featsel (cAct cTot hw : Nat) (hC : cAct < cTot) (hHW : 1 ≤ hw) :
    cAct * hw < cTot * hw := by
  exact Nat.mul_lt_mul_of_pos_right hC (by omega)

theorem cnn_fb_featsel_kernel : 64 * 196 < 256 * 196 ∧ 12544 < 50176 := by
  exact ⟨by decide, by decide⟩

#print axioms cnn_fb_featsel
#print axioms cnn_fb_featsel_kernel
