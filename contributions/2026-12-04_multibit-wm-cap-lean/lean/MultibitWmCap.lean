/-!
# Multi-Bit Watermark User-Capacity Disjoint Decoding-Ball Packing Bound (arXiv:2612.05028)
Original paper: Xiao Ren, Zhikun Zhang, Linkang Du, Yunjun Gao, Min Chen,
*Bit Accuracy is not Enough: Revisiting User Capacity of Multi-bit Watermarks*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Disjoint-Ball User-Capacity Monotonicity proving that when `u` users with decoding-ball volume `b` pack into codeword space `u * b <= S`, enlarging codeword space `S <= S'` or tightening ball volume `b' <= b` preserves valid packing `u * b' <= S'`:
2. Zero-axiom `[]` `(u = 8, b = 32, S = 256)` multi-bit watermark kernel.
-/

theorem multibit_wm_cap (u b b' S S' : Nat)
    (hB : b' ≤ b) (hS : S ≤ S') (hPack : u * b ≤ S) :
    u * b' ≤ S' := by
  exact Nat.le_trans (Nat.mul_le_mul_left u hB) (Nat.le_trans hPack hS)

theorem multibit_wm_kernel : 8 * 16 ≤ 256 ∧ 8 * 32 ≤ 256 := by
  exact ⟨by decide, by decide⟩

#print axioms multibit_wm_cap
#print axioms multibit_wm_kernel
