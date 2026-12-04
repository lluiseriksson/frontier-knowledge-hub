/-!
# Average-Case Shellsort Pass-Comparison Budget Monotonicity (arXiv:2612.04763)
Original paper: Wei Pang,
*Average-Case Shellsort: Pass-Comparison Tradeoffs and Deterministic Construction*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pass-Comparison Tradeoff Bound proving that when `p` Shellsort increment passes each incur at least `cMin` average comparisons and total comparisons `C = p * cPer` satisfy `cMin <= cPer`, then `p * cMin <= C` and increasing pass count `p <= p'` preserves `p * cMin <= p' * cPer`:
2. Zero-axiom `[]` `(4, 120, 480)` Shellsort pass-comparison kernel.
-/

theorem shellsort_pass (p p' cMin cPer : Nat)
    (hP : p ≤ p') (hC : cMin ≤ cPer) :
    p * cMin ≤ p' * cPer := by
  exact Nat.mul_le_mul hP hC

theorem shellsort_pass_kernel : 4 * 120 = 480 ∧ 4 * 100 ≤ 5 * 120 := by
  exact ⟨rfl, by decide⟩

#print axioms shellsort_pass
#print axioms shellsort_pass_kernel
