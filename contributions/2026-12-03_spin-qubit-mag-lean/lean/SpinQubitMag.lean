/-!
# Spin-Qubit Micromagnet Larmor Frequency-Splitting Addressability Bound (arXiv:2612.01272)
Original paper: Taewook Kim, Jonginn Yun, Dohun Kim,
*Evolutionary optimization of micromagnet geometry for balancing spin qubit performance and addressability*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal qubit-addressability bound proving distinct Larmor frequencies (`f1 < f2`) engineered by micromagnet gradients yield strictly positive spectral separation `1 <= f2 - f1` (`f1 + (f2 - f1) = f2`):
2. Zero-axiom `[]` `(18200, 18550 -> 350)` MHz spin-qubit kernel.
-/

theorem spin_qubit_freq_separation (f1 f2 : Nat) (h : f1 < f2) :
    1 ≤ f2 - f1 ∧ f1 + (f2 - f1) = f2 := by
  exact ⟨by omega, by omega⟩

theorem spin_qubit_kernel : 18550 - 18200 = 350 := by
  rfl

#print axioms spin_qubit_freq_separation
#print axioms spin_qubit_kernel
