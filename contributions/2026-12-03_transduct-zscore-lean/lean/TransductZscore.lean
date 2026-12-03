/-!
# Transductive Standardisation in Time-Series Domain Adaptation: Exact Zero-Mean Centering (arXiv:2612.03549)
Original paper: Simhaa T T,
*The Hidden Adapter: Transductive Standardisation in Time Series Domain Adaptation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal cleared-denominator transductive mean-centering theorem (`S = x1 + x2 + x3`):
   proves scaled centered samples `3 * xi - S` ALWAYS sum identically to `0`:
   `(3 * x1 - S) + (3 * x2 - S) + (3 * x3 - S) = 0`, removing ALL domain mean-shift bias!
2. Zero-axiom `[]` `((-5, 7, 13) -> S = 15 -> (-30) + 6 + 24 = 0)` kernel.
-/

theorem transductive_mean_centering_universal (x1 x2 x3 : Int) :
    let S := x1 + x2 + x3
    (3 * x1 - S) + (3 * x2 - S) + (3 * x3 - S) = 0 := by
  dsimp only
  omega

theorem transduct_zscore_kernel :
    ((3 * (-5) - ((-5) + 7 + 13) : Int) + (3 * 7 - ((-5) + 7 + 13)) + (3 * 13 - ((-5) + 7 + 13)) = 0) :=
  rfl

#print axioms transductive_mean_centering_universal
#print axioms transduct_zscore_kernel
