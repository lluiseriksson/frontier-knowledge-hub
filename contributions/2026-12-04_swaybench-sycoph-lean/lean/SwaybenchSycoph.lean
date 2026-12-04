/-!
# SwayBench Two-Way Multi-Turn Sycophancy Directional-Bias Decomposition (arXiv:2612.02296)
Original paper: Tanish Taneja, Ritvik Rastogi, Anshuman Mishra, Abhishek Sagar,
*SwayBench: A Two-Way Benchmark for Sycophancy Across Multi-Turn Conversations*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal two-way sway reconstruction proving total stance flips `T = fPos + fNeg` and signed directional bias `B = fPos - fNeg` uniquely recover both flip directions (`T + B = 2 * fPos ∧ T - B = 2 * fNeg`) on `Int`:
2. Zero-axiom `[]` `(38, 22 -> T=60, B=16)` SwayBench kernel.
-/

theorem swaybench_twoway_decomp (fPos fNeg : Int) :
    (fPos + fNeg) + (fPos - fNeg) = 2 * fPos ∧ (fPos + fNeg) - (fPos - fNeg) = 2 * fNeg := by
  exact ⟨by omega, by omega⟩

theorem swaybench_kernel : ((38 : Int) + 22) + (38 - 22) = 2 * 38 := by
  rfl

#print axioms swaybench_twoway_decomp
#print axioms swaybench_kernel
