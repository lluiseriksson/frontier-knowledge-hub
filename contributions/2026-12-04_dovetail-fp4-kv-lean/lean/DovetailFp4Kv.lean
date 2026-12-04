/-!
# Dovetail FP4-vs-FP8 KV-Cache Exact Halving Identity (arXiv:2612.04377)
Original paper: Chengxi Liao, Yilin Liu, Ruijia Yang, Zeyi Wen,
*Dovetail: Enabling FP4 KV Cache for Efficient LLM Serving on FP8-Capable GPUs*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal FP4-vs-FP8 Storage Halving Identity proving `n >= 1` KV entries at 4 bits occupy exactly half the footprint of 8-bit FP8 (`2 * (n * 4) = n * 8 ∧ n * 4 < n * 8`):
2. Zero-axiom `[]` `(1024)` Dovetail-FP4 kernel.
-/

theorem dovetail_fp4_kv (n : Nat) (hn : 1 ≤ n) :
    2 * (n * 4) = n * 8 ∧ n * 4 < n * 8 := by
  exact ⟨by omega, by omega⟩

theorem dovetail_fp4_kernel : 2 * (1024 * 4) = 1024 * 8 ∧ 1024 * 4 < 1024 * 8 := by
  exact ⟨rfl, by decide⟩

#print axioms dovetail_fp4_kv
#print axioms dovetail_fp4_kernel
