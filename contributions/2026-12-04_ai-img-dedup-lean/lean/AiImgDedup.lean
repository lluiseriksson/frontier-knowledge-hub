/-!
# Cloud-Native AI Container Chunk-Deduplication Storage Savings (arXiv:2612.05677)
Original paper: Shupie Lin, Zhengzhi Xin, Jingxin Hu, Yuhang Pei, Mingyang Liu, Congming Gao, Jiwu Shu,
*High-Efficient Deduplication for Cloud-Native AI Container Images*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Chunk-Deduplication Savings proving storing `u < tot` unique content-addressed chunks of block size `b >= 1` strictly shrinks storage `u * b < tot * b` with exact reclaimed space `(tot - u) * b`:
2. Zero-axiom `[]` `(120 * 4096 + 280 * 4096 = 400 * 4096)` container-dedup kernel.
-/

theorem ai_img_dedup (u tot b : Nat) (hU : u < tot) (hB : 1 ≤ b) :
    u * b < tot * b ∧ u * b + (tot - u) * b = tot * b := by
  have h1 : u * b < tot * b := Nat.mul_lt_mul_of_pos_right hU (by omega)
  have h2 : u * b + (tot - u) * b = tot * b := by
    rw [← Nat.add_mul, Nat.add_sub_of_le (Nat.le_of_lt hU)]
  exact ⟨h1, h2⟩

theorem ai_img_dedup_kernel :
    120 * 4096 < 400 * 4096 ∧ 120 * 4096 + (400 - 120) * 4096 = 400 * 4096 := by
  exact ⟨by decide, rfl⟩

#print axioms ai_img_dedup
#print axioms ai_img_dedup_kernel
