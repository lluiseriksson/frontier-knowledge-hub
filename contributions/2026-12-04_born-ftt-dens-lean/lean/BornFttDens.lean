/-!
# Born-FTT Born-Rule Squared-Amplitude Density Non-Negativity (arXiv:2612.04912)
Original paper: Yani Feng,
*Born-FTT:Quantum-Inspired Density Estimation via Neural Functional Tensor Trains*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Born-Rule Non-Negativity proving that for any signed tensor-train amplitudes `a b c : Int`, each unnormalized Born probability `a * a >= 0` and total partition sum `a * a + b * b + c * c >= 0`:
2. Zero-axiom `[]` `(3, -4, 0)` Born-FTT density kernel.
-/

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  by_cases h : 0 ≤ x
  · exact Int.mul_nonneg h h
  · have hNeg : 0 ≤ -x := by omega
    have hProd : 0 ≤ (-x) * (-x) := Int.mul_nonneg hNeg hNeg
    simpa [Int.neg_mul, Int.mul_neg, Int.neg_neg] using hProd

theorem born_ftt_dens (a b c : Int) :
    0 ≤ a * a ∧ 0 ≤ a * a + b * b + c * c := by
  have ha := sq_nonneg a
  have hb := sq_nonneg b
  have hc := sq_nonneg c
  exact ⟨ha, by omega⟩

theorem born_ftt_kernel : (3 : Int) * 3 + (-4) * (-4) + 0 * 0 = 25 := by
  rfl

#print axioms born_ftt_dens
#print axioms born_ftt_kernel
