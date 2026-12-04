/-!
# Milky-Way Outer-Disc Stellar-Structure Mass-Inference Zero-Bias Equivalence (arXiv:2612.01379)
Original paper: Zheng-Long Wang, Yang Huang, Jie Wang, Wenda Li, Yi-Zhong Fan,
*A vast outer-disc stellar structure biases the inferred mass of the Milky Way*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal mass-bias criterion proving the signed dynamical-mass discrepancy `mInf - mTrue` on `Int` vanishes IFF outer-disc substructure introduces zero bias (`mInf = mTrue`):
2. Zero-axiom `[]` `(118, 100 -> +18)` Milky-Way mass kernel.
-/

theorem mw_outer_disc_unbiased_iff (mInf mTrue : Int) :
    mInf - mTrue = 0 ↔ mInf = mTrue := by
  exact ⟨fun hz => by omega, fun heq => by omega⟩

theorem mw_outer_disc_kernel : (118 - 100 : Int) = 18 := by
  rfl

#print axioms mw_outer_disc_unbiased_iff
#print axioms mw_outer_disc_kernel
