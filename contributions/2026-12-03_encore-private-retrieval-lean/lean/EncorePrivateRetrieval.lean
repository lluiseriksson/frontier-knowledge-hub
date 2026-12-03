/-!
# ENCORE: Two-Stage Quantized Private Information Retrieval (arXiv:2612.03596)
Original paper: Yunki Kim, Sunpill Kim, Hyunjung Son, and Jae Hong Seo,
*ENCORE: Private Retrieval Beyond Vector Similarity*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal two-stage quantized-PIR bandwidth-dominance theorem:
   scanning `N` passages at `b_q`-bit quantization plus reranking top-`K` candidates at
   full `b_f`-bit precision (`b_q < b_f`, `K < N`) strictly beats full-precision single-stage
   retrieval (`b_q * N + b_f * K < b_f * N`) whenever `b_f * K < (b_f - b_q) * N`!
2. Zero-axiom `[]` `(FP32 -> 2-bit: 16x raw, 12.8x with metadata, 2640 < 32000)` kernel.
-/

theorem two_stage_pir_bandwidth_win_universal (bq bf N K : Int)
    (hwin : bf * K < (bf - bq) * N) :
    bq * N + bf * K < bf * N := by
  have hsub : (bf - bq) * N = bf * N - bq * N := Int.sub_mul bf bq N
  rw [hsub] at hwin
  omega

theorem encore_private_retrieval_kernel :
    ((32 : Nat) / 2 = 16) ∧
    ((126 * 5 : Int) ≤ 64 * 10) ∧ ((64 * 10 : Int) ≤ 130 * 5) ∧
    ((2 * 1000 + 32 * 20 : Int) < 32 * 1000) :=
  ⟨rfl, by decide, by decide, by decide⟩

#print axioms two_stage_pir_bandwidth_win_universal
#print axioms encore_private_retrieval_kernel
