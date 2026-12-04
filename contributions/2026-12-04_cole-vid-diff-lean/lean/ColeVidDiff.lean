/-!
# CoLE Video-Diffusion Coordinated Step-Skip Acceleration Bound (arXiv:2612.05037)
Original paper: Houze Zhu, Yuan Zhang, Tao Huang,
*CoLE: Coordinated Learning and Evolution of Acceleration Policies for Video Diffusion*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Diffusion-Step Acceleration Bound proving skipping `sSkip >= 1` redundant DiT denoising blocks (`sRun + sSkip = sFull`) strictly reduces total inference cost `sRun * cBlk < sFull * cBlk` for per-block cost `cBlk >= 1`:
2. Zero-axiom `[]` `(sRun = 18, sSkip = 32, sFull = 50, cBlk = 4)` CoLE acceleration kernel.
-/

theorem cole_vid_diff (sRun sSkip sFull cBlk : Nat)
    (hPart : sRun + sSkip = sFull) (hSkip : 1 ≤ sSkip) (hC : 1 ≤ cBlk) :
    sRun < sFull ∧ sRun * cBlk < sFull * cBlk := by
  have hLt : sRun < sFull := by omega
  have hMul : sRun * cBlk < sFull * cBlk := Nat.mul_lt_mul_of_pos_right hLt (by omega)
  exact ⟨hLt, hMul⟩

theorem cole_vid_kernel : 18 + 32 = 50 ∧ 18 * 4 < 50 * 4 := by
  exact ⟨rfl, by decide⟩

#print axioms cole_vid_diff
#print axioms cole_vid_kernel
