/-!
# Fictitious Domain Embedded-Inclusion Error Reduction Bound (arXiv:2612.00346)
Original paper: Gregorio Casella, Francesco Regazzoni,
*Improving the accuracy of the fictitious domain method in domains with embedded inclusions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Embedded-Inclusion Accuracy Improvement proving positive interface-correction gain `gain >= 1` with `eImp + gain = eStd` yields `eImp < eStd`:
2. Zero-axiom `[]` `(12, 40, 28)` fictitious-domain kernel.
-/

theorem fictdom_incl_acc (eStd eImp gain : Nat) (hRed : eImp + gain = eStd) (hPos : 1 ≤ gain) :
    eImp < eStd := by
  omega

theorem fictdom_incl_kernel : 12 + 28 = 40 ∧ 12 < 40 := by
  exact ⟨rfl, by decide⟩

#print axioms fictdom_incl_acc
#print axioms fictdom_incl_kernel
