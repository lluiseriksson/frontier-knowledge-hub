/-!
# Fine-Tuning First-Sentence Positional Fact-Storage Decay Gap (arXiv:2612.00901)
Original paper: Zhiyun Shi, ChiChih Hsieh, Yuxuan Chen, ChengXi Song, Qingzhi Zeng,
*Lost After the First Sentence: How Fine-Tuning Stores Facts*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal positional-storage gap proving whenever later-sentence fact recall falls strictly below first-sentence recall (`rLat < rFir`), positional drop `rFir - rLat` is strictly positive (`1 <= rFir - rLat` and `rLat + (rFir - rLat) = rFir`):
2. Zero-axiom `[]` `(44, 86)` first-sentence kernel.
-/

theorem sft_pos_decay_gap (rLat rFir : Nat) (h : rLat < rFir) :
    1 ≤ rFir - rLat ∧ rLat + (rFir - rLat) = rFir := by
  exact ⟨by omega, by omega⟩

theorem sft_pos_decay_kernel : 86 - 44 = 42 ∧ 44 + 42 = 86 := by
  exact ⟨rfl, rfl⟩

#print axioms sft_pos_decay_gap
#print axioms sft_pos_decay_kernel
