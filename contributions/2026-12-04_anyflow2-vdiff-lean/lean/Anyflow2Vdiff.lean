/-!
# AnyFlow 2.0 Distilled Video-Diffusion Few-Step Inference Speedup Bound (arXiv:2612.05524)
Original paper: Yuchao Gu, Guian Fang, Yiren Song, Junyi Wu, Lan Chen, Jingyu Xin, Yuxin Jiang, Guanqi Zhan, Liming Lu, Junyu Chen, Wenhang Ge, Qi Mao, Yixuan Ye, Dongyue Lu, Junchao Huang, Mike Zheng Shou, Song Han, Han Cai,
*AnyFlow 2.0: Large-Scale Video Diffusion Distillation with Distributional Trajectory Regression*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Trajectory-Distillation Speedup proving distilling an `sTeach`-step teacher down to `sStud` student steps (`sStud + sSave = sTeach`, `1 <= sSave`) strictly cuts per-video NFE across `nClips >= 1` clips: `nClips * sStud < nClips * sTeach`:
2. Zero-axiom `[]` `(sStud = 4, sSave = 46, sTeach = 50, nClips = 10)` AnyFlow 2.0 kernel.
-/

theorem anyflow2_vdiff (sStud sSave sTeach nClips : Nat)
    (hDist : sStud + sSave = sTeach) (hSav : 1 ≤ sSave) (hC : 1 ≤ nClips) :
    sStud < sTeach ∧ nClips * sStud < nClips * sTeach := by
  have hLt : sStud < sTeach := by omega
  have hMul : nClips * sStud < nClips * sTeach := Nat.mul_lt_mul_of_pos_left hLt (by omega)
  exact ⟨hLt, hMul⟩

theorem anyflow2_kernel : 4 + 46 = 50 ∧ 10 * 4 < 10 * 50 := by
  exact ⟨rfl, by decide⟩

#print axioms anyflow2_vdiff
#print axioms anyflow2_kernel
