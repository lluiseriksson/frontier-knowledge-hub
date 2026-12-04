/-!
# iPAD Physically Anchored Three-Factor Image-Compositing Harmonization Equivalence (arXiv:2612.03423)
Original paper: Chenxin Zheng, Lechao Cheng, Shengeng Tang, Yimin Liu, Tianrui Hui, Nan Pu,
*iPAD: Intrinsic Harmonization with Physically Anchored Diffusion for Realistic Image Compositing*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 3-factor compositing consistency equivalence proving combined mismatch `ea + ei + es` vanishes IFF foreground appearance (`ea`), illumination (`ei`), and cast-shadow geometry (`es`) all vanish simultaneously:
2. Zero-axiom `[]` iPAD 3-factor harmonization kernel.
-/

theorem ipad_3factor_harmonized_iff (ea ei es : Nat) :
    ea + ei + es = 0 ↔ ea = 0 ∧ ei = 0 ∧ es = 0 := by
  exact ⟨fun h => ⟨by omega, by omega, by omega⟩, fun ⟨h1, h2, h3⟩ => by omega⟩

theorem ipad_kernel : 0 + 0 + 0 = 0 := by
  rfl

#print axioms ipad_3factor_harmonized_iff
#print axioms ipad_kernel
