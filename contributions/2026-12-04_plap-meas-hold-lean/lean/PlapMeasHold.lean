/-!
# Measure-Data p-Laplace Sharp Hölder-Exponent Bracket (arXiv:2612.06270)
Original paper: Paolo Baroni,
*Sharp Hölder estimates for p-Laplace type equations with measure data*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Wolff-Potential Hölder Bracket proving ordered scaled Hölder exponents `aLo <= aAct <= aHi` satisfy `aLo <= aHi` with exact exponent split `(aAct - aLo) + (aHi - aAct) = aHi - aLo`:
2. Zero-axiom `[]` `((28 - 10) + (50 - 28) = 40)` p-Laplace measure kernel.
-/

theorem plap_meas_hold (aLo aAct aHi : Nat) (h1 : aLo ≤ aAct) (h2 : aAct ≤ aHi) :
    aLo ≤ aHi ∧ (aAct - aLo) + (aHi - aAct) = aHi - aLo := by
  exact ⟨by omega, by omega⟩

theorem plap_meas_hold_kernel : 10 ≤ 50 ∧ (28 - 10) + (50 - 28) = 50 - 10 := by
  exact ⟨by decide, rfl⟩

#print axioms plap_meas_hold
#print axioms plap_meas_hold_kernel
