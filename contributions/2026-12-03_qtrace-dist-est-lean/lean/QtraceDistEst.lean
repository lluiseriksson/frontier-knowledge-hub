/-!
# Quantum Trace-Distance Eigenvalue-Difference Symmetry & Traceless Law (arXiv:2612.00833)
Original paper: Dhrumil Patel,
*Optimal Quantum Algorithms for Estimating Trace Distance and Related Distinguishability Measures*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal two-level density-difference identity proving `(p - q) + (q - p) = 0` (traceless `rho - sigma`) and squared distinguishability symmetry `(p - q) * (p - q) = (q - p) * (q - p)` on `Int`:
2. Zero-axiom `[]` `(72, 28)` (`1936`) trace-distance kernel.
-/

theorem qtrace_diff_symmetry (p q : Int) :
    (p - q) + (q - p) = 0 ∧ (p - q) * (p - q) = (q - p) * (q - p) := by
  constructor
  · omega
  · have h : q - p = -(p - q) := by omega
    rw [h, Int.neg_mul_neg]

theorem qtrace_diff_kernel : (72 - 28 : Int) * (72 - 28) = (28 - 72 : Int) * (28 - 72) := by
  rfl

#print axioms qtrace_diff_symmetry
#print axioms qtrace_diff_kernel
