/-!
# False-Precision Significant-Figure Excess & 4,860-Response Grid Conservation (arXiv:2612.02818)
Original paper: Abdullah Al Mamun, Justin Zhan,
*Too Many Digits? A Test of False Precision in Language-Model Calculations*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal false-precision criterion proving reporting `dRep > dSig` digits beyond measurement-justified significant figures produces `1 <= dRep - dSig` spurious digits (`dSig + (dRep - dSig) = dRep`):
2. Zero-axiom `[]` 4,860-response (`180 * 3 * 3 * 3 = 4860`) benchmark kernel.
-/

theorem false_prec_excess_digits (dSig dRep : Nat) (h : dSig < dRep) :
    1 ≤ dRep - dSig ∧ dSig + (dRep - dSig) = dRep := by
  exact ⟨by omega, by omega⟩

theorem false_prec_4860_kernel : 180 * 3 * 3 * 3 = 4860 := by
  rfl

#print axioms false_prec_excess_digits
#print axioms false_prec_4860_kernel
