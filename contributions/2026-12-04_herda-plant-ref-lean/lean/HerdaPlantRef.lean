/-!
# HeRDA Healthy-Reference Domain-Shift Cancellation Identity (arXiv:2612.01158)
Original paper: Tatsuki Azegami, Takuro Kawada, Yuji Arima, Hitoshi Iyatomi,
*HeRDA: Healthy-Reference Domain Adaptation for Plant Disease Diagnosis*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal domain-shift cancellation proving differencing a diseased plant feature against an in-domain healthy reference cancels any shared additive domain shift `s` (`(xDis + s) - (xHlth + s) = xDis - xHlth`):
2. Zero-axiom `[]` `(72, 50, 15)` HeRDA kernel.
-/

theorem herda_shift_cancel (xDis xHlth s : Int) :
    (xDis + s) - (xHlth + s) = xDis - xHlth := by
  omega

theorem herda_kernel : ((72 : Int) + 15) - ((50 : Int) + 15) = 22 ∧ (72 : Int) - 50 = 22 := by
  exact ⟨rfl, rfl⟩

#print axioms herda_shift_cancel
#print axioms herda_kernel
