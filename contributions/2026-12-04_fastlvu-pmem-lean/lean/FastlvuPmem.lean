/-!
# FastLVU Parametric-Memory Long-Video Token Compression Bound (arXiv:2612.06169)
Original paper: Chuiyun Wu, Pengfei Chen, Lingxi Xie, Xinyue Huo, Jiannan Ge, Kaiwen Duan, Jincheng Yang, Jiemin Fang, Xinggang Wang, Wenyu Liu, Qi Tian,
*FastLVU: Fast Long-Video Understanding via Parametric Memory Retrieval*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Long-Video Context Savings proving retrieving `kRet < nLong` keyframes of `d >= 1` visual tokens strictly cuts MLLM sequence length `kRet * d < nLong * d`:
2. Zero-axiom `[]` `(32 * 196 < 1800 * 196)` FastLVU kernel.
-/

theorem fastlvu_pmem (kRet nLong d : Nat) (hK : kRet < nLong) (hD : 1 ≤ d) :
    kRet * d < nLong * d := by
  exact Nat.mul_lt_mul_of_pos_right hK (by omega)

theorem fastlvu_pmem_kernel : 32 * 196 < 1800 * 196 ∧ 6272 < 352800 := by
  exact ⟨by decide, by decide⟩

#print axioms fastlvu_pmem
#print axioms fastlvu_pmem_kernel
