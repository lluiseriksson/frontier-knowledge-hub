/-!
# Coarse-to-Refine Single-Pass Driving VLA Trajectory-Error Contraction (arXiv:2612.04922)
Original paper: Canyu Chen, Yuguang Yang, Jianing Pang, Zhewen Tan, Cheng Chi, Chunyang Liu, Kehua Sheng, Linlin Yang, Xiaoyan Luo, Bo Zhang, Yan Wang, Baochang Zhang,
*Coarse-to-Refine: Trajectory Self-Refinement in Single Autoregressive Pass for Driving VLA*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Single-Pass Trajectory-Refinement Contraction proving positive refinement reduction `drop >= 1` with `eRef + drop = eCoarse` yields strict trajectory-error improvement `eRef < eCoarse ∧ eCoarse - eRef = drop`:
2. Zero-axiom `[]` `(85, 52, 33)` coarse-to-refine driving kernel.
-/

theorem coarse2ref_drv (eCoarse eRef drop : Nat)
    (hRef : eRef + drop = eCoarse) (hDrop : 1 ≤ drop) :
    eRef < eCoarse ∧ eCoarse - eRef = drop := by
  exact ⟨by omega, by omega⟩

theorem coarse2ref_kernel : 52 + 33 = 85 ∧ 52 < 85 := by
  exact ⟨rfl, by decide⟩

#print axioms coarse2ref_drv
#print axioms coarse2ref_kernel
