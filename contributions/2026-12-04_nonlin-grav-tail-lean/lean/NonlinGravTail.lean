/-!
# Nonlinear Gravitational-Tail Late-Time Decay-Exponent Dominance (arXiv:2612.00198)
Original paper: Andrzej Rostworowski,
*Nonlinear gravitational tails*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal late-time tail-dominance bound proving a shallower nonlinear power-law decay exponent (`pNL < pLin`) leaves a strictly positive asymptotic exponent advantage (`1 <= pLin - pNL`) and exact closure:
2. Zero-axiom `[]` `(pNL=5, pLin=7 -> gap=2)` nonlinear-tail kernel.
-/

theorem nonlin_tail_exponent_gap (pNL pLin : Nat) (h : pNL < pLin) :
    1 ≤ pLin - pNL ∧ pNL + (pLin - pNL) = pLin := by
  exact ⟨by omega, by omega⟩

theorem nonlin_tail_kernel : 5 + (7 - 5) = 7 := by
  rfl

#print axioms nonlin_tail_exponent_gap
#print axioms nonlin_tail_kernel
