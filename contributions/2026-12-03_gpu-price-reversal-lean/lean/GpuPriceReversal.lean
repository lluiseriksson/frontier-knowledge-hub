/-!
# When GPU Price Measures Disagree: Benchmark Sensitivity (arXiv:2612.00970)
Original paper: Jooya Wong, Genliang Liu, Huaizhi Cao,
*When GPU Price Measures Disagree: A Multi-Source Analysis of Benchmark Sensitivity*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal price-index sign-reversal theorem:
   for ANY two-tier GPU market where tier-1 price increases (`delta1 > 0`) and tier-2 price
   decreases (`delta2 < 0`) with `delta1 + delta2 < 0` (so unweighted average falls!),
   there exists a positive volume weight `(w1, w2)` (explicitly `w1 = 1 - delta2, w2 = 1`)
   making the weighted price index STRICTLY INCREASE (`w1 * delta1 + w2 * delta2 > 0`)!
   (Formally proving why identical GPU quotes support opposite compute-cost trend headlines!)
2. Zero-axiom `[]` `(3-tier witness: mean 15 -> 14 down, median 4 -> 5 up, weighted 31 -> 37 up)` kernel.
-/

theorem gpu_price_index_sign_reversal_universal (d1 d2 : Int)
    (h1 : 0 < d1) (h2 : d2 < 0) :
    ∃ w1 w2 : Int, 0 < w1 ∧ 0 < w2 ∧ 0 < w1 * d1 + w2 * d2 := by
  refine ⟨1 - d2, 1, by omega, by omega, ?_⟩
  rw [Int.sub_mul, Int.one_mul, Int.one_mul]
  have hneg : 0 < (-d2) * d1 := Int.mul_pos (by omega) h1
  have hge : -d2 ≤ (-d2) * d1 := by
    have h1le : (1 : Int) ≤ d1 := by omega
    have hm := Int.mul_le_mul_of_nonneg_left h1le (show 0 ≤ -d2 by omega)
    rw [Int.mul_one] at hm
    exact hm
  have hcomm : (-d2) * d1 = -(d2 * d1) := Int.neg_mul d2 d1
  omega

theorem gpu_price_reversal_kernel :
    ((2 + 5 + 7 : Int) < 1 + 4 + 10) ∧
    ((4 : Int) < 5) ∧
    ((5 * 1 + 4 * 4 + 1 * 10 : Int) < 5 * 2 + 4 * 5 + 1 * 7) :=
  ⟨by decide, by decide, by decide⟩

#print axioms gpu_price_index_sign_reversal_universal
#print axioms gpu_price_reversal_kernel
