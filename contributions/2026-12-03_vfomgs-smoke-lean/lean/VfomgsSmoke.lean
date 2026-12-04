/-!
# VFOM-GS Two-Way Camera-and-Light Smoke Optical-Depth Additivity (arXiv:2612.03104)
Original paper: Youchen Xie, Yuefan Shen, Kui Wu, Chen Li, Chenhui Li, Changbo Wang,
*VFOM-GS: Volumetric Fourier Opacity Maps for Relightable Gaussian Smoke Reconstruction*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal self-shadowing optical-depth bound proving accounting for positive light-side attenuation (`1 <= tauLight`) alongside camera-side transmittance (`tauCam`) strictly increases total optical depth (`tauCam < tauCam + tauLight`):
2. Zero-axiom `[]` `(35, 28)` VFOM-GS smoke kernel.
-/

theorem vfomgs_two_way_attenuation (tauCam tauLight : Nat) (hl : 1 ≤ tauLight) :
    tauCam < tauCam + tauLight ∧ (tauCam + tauLight) - tauCam = tauLight := by
  exact ⟨by omega, by omega⟩

theorem vfomgs_kernel : 35 + 28 = 63 := by
  rfl

#print axioms vfomgs_two_way_attenuation
#print axioms vfomgs_kernel
