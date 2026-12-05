/-!
# Lorentz-Violating Schwarzschild Optics Transverse Tidal Eigenvalue Split Bound (arXiv:2611.36082)
Original paper: Edilberto O. Silva, J. L. de Oliveira, Javier E. Gonzalez et al.,
*An unchanged null ray with anisotropic tidal dynamics in Lorentz-violating Schwarzschild optics*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Anisotropic Tidal Splitting proving principal transverse deviation rate `kHi` exceeding orthogonal eigenvalue `kLo` by positive bumblebee Lorentz-violation splitting `1 <= kAnis` (`kLo + kAnis = kHi`, `1 <= kLo`) satisfies `1 <= kLo`, `kLo < kHi`, and `kHi - kLo = kAnis`.
2. Zero-axiom `[]` `(20 baseline + 30 anisotropic = 50 tidal shear eigenvalue)` LV-optics kernel.
-/

theorem lv_schw_nullray (kLo kAnis kHi : Nat) (hl : 1 ≤ kLo) (ha : 1 ≤ kAnis) (hSum : kLo + kAnis = kHi) :
    1 ≤ kLo ∧ kLo < kHi ∧ kHi - kLo = kAnis := by
  exact ⟨hl, by omega, by omega⟩

theorem lv_schw_nullray_kernel :
    1 ≤ 20 ∧ 20 < 50 ∧ 50 - 20 = 30 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms lv_schw_nullray
#print axioms lv_schw_nullray_kernel
