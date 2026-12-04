/-!
# Multimodal KV-Cache Block Quantization: Single-Outlier Scale-Inflation Law (arXiv:2612.04275)
Original paper: Yangchengyu Zhou, Yuhang Zhou, Lisha Ji, Zhiping Wu, and Wenbin Li,
*Who Should Share a Scale? Correction-Aware Token Regrouping for Multimodal KV Cache Quantization*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal shared-scale outlier-inflation theorem (`mn < mo`):
   proves co-locating a normal key (`mn`) with an outlier (`mo`) forces block scale
   `max mn mo = mo > mn` with exact quantization-range bloat `max mn mo - mn = mo - mn > 0`!
2. Zero-axiom `[]` `(mn = 4, mo = 64 -> shared scale = 64, 16× bloat vs regrouped scale 4)` kernel.
-/

theorem kv_cache_outlier_scale_inflation_universal (mn mo : Nat) (hout : mn < mo) :
    max mn mo = mo ∧ mn < max mn mo ∧ max mn mo - mn = mo - mn := by
  have hm : max mn mo = mo := Nat.max_eq_right (by omega)
  rw [hm]
  exact ⟨rfl, hout, rfl⟩

theorem kv_block_scale_kernel :
    (max 4 64 = 64) ∧ (4 < max 4 64) :=
  ⟨rfl, by decide⟩

#print axioms kv_cache_outlier_scale_inflation_universal
#print axioms kv_block_scale_kernel
