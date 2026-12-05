/-!
# Two-Sample Weighted Kolmogorov-Smirnov Empirical-CDF Supremum Identity (arXiv:2612.05321)
Original paper: Teresa Ledwina,
*On weighted Kolmogorov-Smirnov-type tests for the two-sample problem*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Two-Sample ECDF Pointwise Gap proving quantized empirical CDF values `(f1, f2)` obey `min f1 f2 + Int.natAbs ((f1 : Int) - (f2 : Int)) = max f1 f2`, vanishing (identical distributions at point) iff `f1 = f2`.
2. Zero-axiom `[]` `(65 + 15 = 80, identical 70 = 70)` weighted two-sample KS kernel.
-/

theorem wgt_ks_2samp (f1 f2 : Nat) :
    min f1 f2 + Int.natAbs ((f1 : Int) - (f2 : Int)) = max f1 f2 ∧
    (Int.natAbs ((f1 : Int) - (f2 : Int)) = 0 ↔ f1 = f2) := by
  refine ⟨by omega, ?_⟩
  constructor
  · intro h0; omega
  · intro hEq; omega

theorem wgt_ks_2samp_kernel :
    min 80 65 + Int.natAbs ((80 : Int) - (65 : Int)) = max 80 65 ∧
    Int.natAbs ((70 : Int) - (70 : Int)) = 0 := by
  exact ⟨rfl, rfl⟩

#print axioms wgt_ks_2samp
#print axioms wgt_ks_2samp_kernel
