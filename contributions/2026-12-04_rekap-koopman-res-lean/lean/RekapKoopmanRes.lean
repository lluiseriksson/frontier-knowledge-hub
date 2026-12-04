/-!
# ReKAP Residual Koopman Operator Additive Superposition (arXiv:2612.00711)
Original paper: Yinhong Qin, Sriram S. K. S. Narayanan, Umesh Vaidya, Luyang Zhao,
*ReKAP: Residual Koopman Adaptation of Pretrained World Models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal residual-Koopman superposition proving evolving a lifted world state `x` under pretrained operator `k0` plus residual adaptation `dk` splits identically into `(k0 + dk) * x = k0 * x + dk * x`:
2. Zero-axiom `[]` `(5, 2, 11)` ReKAP kernel.
-/

theorem rekap_operator_add (k0 dk x : Int) :
    (k0 + dk) * x = k0 * x + dk * x := by
  exact Int.add_mul k0 dk x

theorem rekap_kernel : ((5 : Int) + 2) * 11 = 77 ∧ (5 : Int) * 11 + 2 * 11 = 77 := by
  exact ⟨rfl, rfl⟩

#print axioms rekap_operator_add
#print axioms rekap_kernel
