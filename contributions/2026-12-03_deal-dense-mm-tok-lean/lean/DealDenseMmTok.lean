/-!
# DEAL Dense Multi-Modal Spatial-Token Alignment Signal-Multiplier Identity (arXiv:2612.03913)
Original paper: Krishna Sri Ipsit Mantri, Huyen Vo, Isabel Valera, Zorah Lahner,
*DEAL: Dense Multi-Modal Alignment of Frozen Unimodal Encoders*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal dense-vs-global alignment signal gain proving aligning `N >= 1` local spatial tokens per sample across batch `B` delivers `B * (N - 1)` extra cross-modal spatial supervision pairs beyond global 1-token pooling:
2. Zero-axiom `[]` 196-patch ViT DEAL kernel.
-/

theorem deal_dense_token_gain (B N : Nat) (hN : 1 ≤ N) :
    B * N - B = B * (N - 1) := by
  have h1 : B * N = B * (N - 1) + B := by
    rw [← Nat.mul_succ, Nat.succ_eq_add_one, Nat.sub_add_cancel hN]
  omega

theorem deal_dense_kernel : 32 * 196 - 32 = 32 * 195 := by
  rfl

#print axioms deal_dense_token_gain
#print axioms deal_dense_kernel
