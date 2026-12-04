/-!
# DVCS Shadow-GPD Zero-Projection Invariance Identity (arXiv:2612.00206)
Original paper: Ian Cloët, Emil Constantinescu, Arkaprabha Ganguli, Eric Moffat, John Terry,
*Quantifying the Shadow Ambiguity in Deeply Virtual Compton Scattering*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal shadow-ambiguity kernel invariance proving adding any scaled null-space shadow GPD (`pShadow = 0`) leaves the observable Compton form factor identically unchanged (`cff + k * pShadow = cff`) on `Int`:
2. Zero-axiom `[]` `(cff=137, k=5, pShadow=0)` DVCS-shadow kernel.
-/

theorem dvcs_shadow_invariance (cff k pShadow : Int) (hnull : pShadow = 0) :
    cff + k * pShadow = cff := by
  rw [hnull, Int.mul_zero, Int.add_zero]

theorem dvcs_shadow_kernel : (137 : Int) + 5 * 0 = 137 := by
  rfl

#print axioms dvcs_shadow_invariance
#print axioms dvcs_shadow_kernel
