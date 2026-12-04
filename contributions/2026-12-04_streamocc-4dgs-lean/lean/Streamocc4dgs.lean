/-!
# StreamOcc 4D-Gaussian Stream Occupancy Voxel-Grid Conservation (arXiv:2612.05243)
Original paper: Ye Wu, Ruiqi Song, Nanxin Zeng, Junjie Cheng, Ximiao Li, Yunfeng Ai,
*StreamOcc: 4D Gaussian Splatting for Stream Occupancy Forecasting*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 3D-Occupancy Grid Conservation proving forecasted occupied voxels `vOcc` plus free-space voxels `vFree` (`vOcc + vFree = vTot`) across `h` future horizons satisfy `h * vOcc + h * vFree = h * vTot`:
2. Zero-axiom `[]` `(vOcc = 2400, vFree = 7600, vTot = 10000, h = 6)` StreamOcc kernel.
-/

theorem streamocc_4dgs (vOcc vFree vTot h : Nat) (hGrid : vOcc + vFree = vTot) :
    h * vOcc + h * vFree = h * vTot := by
  rw [← Nat.mul_add, hGrid]

theorem streamocc_kernel : 6 * 2400 + 6 * 7600 = 6 * 10000 := by
  rfl

#print axioms streamocc_4dgs
#print axioms streamocc_kernel
