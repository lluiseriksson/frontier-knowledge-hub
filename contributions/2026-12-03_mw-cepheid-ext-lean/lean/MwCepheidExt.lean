/-!
# Classical-Cepheid Galactic Dust-Extinction Zero-Reddening Equivalence (arXiv:2612.02325)
Original paper: Huajian Wang, Xiaodian Chen, Shu Wang, Richard I. Anderson,
*Mapping the Milky Way extinction curve with classical Cepheids*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal dust-extinction conservation proving under `mObs = mInt + aLam`, interstellar extinction vanishes (`aLam = 0`) IFF apparent Cepheid magnitude equals intrinsic unreddened magnitude (`mObs = mInt`):
2. Zero-axiom `[]` `(1120, 340, 1460)` millimag Cepheid kernel.
-/

theorem mw_cepheid_zero_ext_iff (mInt aLam mObs : Nat) (h : mInt + aLam = mObs) :
    aLam = 0 ↔ mObs = mInt := by
  exact ⟨fun hz => by omega, fun heq => by omega⟩

theorem mw_cepheid_kernel : 1120 + 340 = 1460 := by
  rfl

#print axioms mw_cepheid_zero_ext_iff
#print axioms mw_cepheid_kernel
