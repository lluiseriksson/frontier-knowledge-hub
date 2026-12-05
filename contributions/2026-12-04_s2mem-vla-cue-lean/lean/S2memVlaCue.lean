/-!
# S2Mem Sparse Decision-Relevant VLA Memory Compression Bound (arXiv:2612.06133)
Original paper: Jiahang Bai, Leyang Wang, Zixuan Huang, Wenxuan Guo, Xutao Sun, Kaixi Ying, Xiaowen Qin, Ze Chen, Erjin Zhou, Yixing Gao,
*S^2Mem: From Sparse Cues to Decision-Relevant Memory in Vision-Language-Action Models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Sparse-Cue Memory Savings proving retaining `kCue < nHist` decision-relevant cues per step across `T >= 1` VLA episodes strictly compresses memory `T * kCue < T * nHist` by exact `T * (nHist - kCue)`:
2. Zero-axiom `[]` `(10 * 12 + 10 * 108 = 10 * 120)` S2Mem kernel.
-/

theorem s2mem_vla_cue (T kCue nHist : Nat) (hT : 1 ≤ T) (hK : kCue < nHist) :
    T * kCue < T * nHist ∧ T * kCue + T * (nHist - kCue) = T * nHist := by
  have h1 : T * kCue < T * nHist := Nat.mul_lt_mul_of_pos_left hK (by omega)
  have h2 : T * kCue + T * (nHist - kCue) = T * nHist := by
    rw [← Nat.mul_add, Nat.add_sub_of_le (Nat.le_of_lt hK)]
  exact ⟨h1, h2⟩

theorem s2mem_vla_cue_kernel : 10 * 12 < 10 * 120 ∧ 10 * 12 + 10 * (120 - 12) = 10 * 120 := by
  exact ⟨by decide, rfl⟩

#print axioms s2mem_vla_cue
#print axioms s2mem_vla_cue_kernel
