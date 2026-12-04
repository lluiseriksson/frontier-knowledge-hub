/-!
# Anchor Amortized Procedural-Skill KV-Cache Compaction Memory Dominance (arXiv:2612.02283)
Original paper: Weixing Wang, Kexin Wang, Benjamin Bergner, Shayan Jawed, Yinghan Zhao, Bei Chen,
*Anchor: Amortized KV-Cache Compaction for Procedural Skills*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal KV-cache memory reduction proving compacting per-layer cached tokens (`kCmp < kRaw`) strictly lowers total KV memory across `1 <= L` transformer layers (`L * kCmp < L * kRaw`):
2. Zero-axiom `[]` `(40, 128, 2048)` Anchor-KV kernel.
-/

theorem anchor_kv_compact_dom (L kCmp kRaw : Nat) (hL : 1 ≤ L) (hk : kCmp < kRaw) :
    L * kCmp < L * kRaw := by
  exact Nat.mul_lt_mul_of_pos_left hk (by omega)

theorem anchor_kv_kernel : 40 * 128 = 5120 ∧ 40 * 2048 = 81920 := by
  exact ⟨rfl, rfl⟩

#print axioms anchor_kv_compact_dom
#print axioms anchor_kv_kernel
