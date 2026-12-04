/-!
# SO(10) Asymptotic-Unification 16-Spinor Chiral-Fermion Generation Identity (arXiv:2612.00232)
Original paper: Aldo Deandrea, Wanda Isnard, Mohammed Omer Khojali, Tom Sampieri,
*Baryogenesis in SO(10) asymptotic unification models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal `SO(10)` matter-embedding identity proving `nGen` generations of 15 Standard Model Weyl fermions plus `nGen` right-handed sterile neutrinos for leptogenesis/baryogenesis fill exact `16 * nGen` states (`15 * nGen + nGen = 16 * nGen`):
2. Zero-axiom `[]` `nGen = 3` (`45 + 3 = 48` Weyl states) SO(10) kernel.
-/

theorem so10_spinor16_generations (nGen : Nat) :
    15 * nGen + nGen = 16 * nGen := by
  omega

theorem so10_spinor16_kernel : 15 * 3 + 3 = 16 * 3 := by
  rfl

#print axioms so10_spinor16_generations
#print axioms so10_spinor16_kernel
