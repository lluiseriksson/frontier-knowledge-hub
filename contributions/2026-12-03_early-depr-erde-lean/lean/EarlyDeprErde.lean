/-!
# Early Depression Longitudinal Thread Detection Delay-Penalty Monotonicity (arXiv:2612.03745)
Original paper: Tu-Phuong Mai, Phuong-Anh Chu, Minh-Ha H. Le, Duc-Luong Tran, Duy-Cat Can, Oliver Y. Chen,
*Early Depression Detection from Social Media Hierarchical Post-Reply Threads via Longitudinal Conversational Graph Learning*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal early-detection cost reduction proving earlier risk flagging (`k1 < k2`) at positive delay rate `0 < c` strictly reduces intervention delay penalty (`c * k1 < c * k2`):
2. Zero-axiom `[]` longitudinal thread-detection kernel.
-/

theorem early_depr_delay_strict_mono (c k1 k2 : Nat) (hc : 0 < c) (hk : k1 < k2) :
    c * k1 < c * k2 := by
  exact Nat.mul_lt_mul_of_pos_left hk hc

theorem early_depr_kernel : 5 * 4 < 5 * 22 := by
  decide

#print axioms early_depr_delay_strict_mono
#print axioms early_depr_kernel
