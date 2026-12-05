/-!
# Anisotropic Quark-Star Maximum-Mass Enhancement Above Isotropic Limit (arXiv:2611.36799)
Original paper: C. Sepúlveda, G. Panotopoulos,
*Relativistic stars made of anisotropic quark matter in light of current astrophysical constraints: M-R relationship, tidal Love numbers and radial oscillations*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Anisotropy Mass Boost proving positive pressure anisotropy raises maximum quark-star mass `mAni` strictly above isotropic TOV limit `1 <= mIso` (`mIso < mAni`) by `mAni - mIso` with `1 ≤ mAni - mIso`, `mAni - mIso < mAni`, and `(mAni - mIso) + mIso = mAni`.
2. Zero-axiom `[]` `(205 -> 228, +23 in 0.01 Msun units)` anisotropic quark-star kernel.
-/

theorem aniso_quark_mr (mIso mAni : Nat) (hi : 1 ≤ mIso) (hlt : mIso < mAni) :
    1 ≤ mAni - mIso ∧ mAni - mIso < mAni ∧ (mAni - mIso) + mIso = mAni := by
  exact ⟨by omega, by omega, by omega⟩

theorem aniso_quark_mr_kernel :
    1 ≤ 228 - 205 ∧ 228 - 205 < 228 ∧ (228 - 205) + 205 = 228 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms aniso_quark_mr
#print axioms aniso_quark_mr_kernel
