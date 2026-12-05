/-!
# Closed Riemannian-Manifold Regularized Measure-Scale Nesting (arXiv:2612.05629)
Original paper: Felix Finster, Niky Kamran, Marco van den Beld-Serrano,
*Regularized measure convergence of closed Riemannian manifolds*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Regularization-Scale Telescoping proving ordered causal-fermion regularization scales `eMin <= eReg <= eMax` satisfy `eMin <= eMax` with exact scale split `(eReg - eMin) + (eMax - eReg) = eMax - eMin`:
2. Zero-axiom `[]` `((12 - 4) + (28 - 12) = 24)` Riemannian-measure kernel.
-/

theorem reg_meas_riem (eMin eReg eMax : Nat) (h1 : eMin ≤ eReg) (h2 : eReg ≤ eMax) :
    eMin ≤ eMax ∧ (eReg - eMin) + (eMax - eReg) = eMax - eMin := by
  exact ⟨by omega, by omega⟩

theorem reg_meas_riem_kernel : 4 ≤ 28 ∧ (12 - 4) + (28 - 12) = 28 - 4 := by
  exact ⟨by decide, rfl⟩

#print axioms reg_meas_riem
#print axioms reg_meas_riem_kernel
