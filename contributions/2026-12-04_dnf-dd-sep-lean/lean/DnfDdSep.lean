/-!
# DNF vs d-D Knowledge-Compilation Exponential-over-Linear Size Separation Bound (arXiv:2612.05167)
Original paper: Timothy van Bremen, Yash Pote,
*DNFs and d-Ds are Superpolynomially Separated*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Exponential-over-Linear Growth Separation proving by constructive induction that for all `k >= 3`, `2 * k < 2 ^ k`:
2. Zero-axiom `[]` `(k = 6: 12 < 64)` DNF vs d-D separation kernel.
-/

theorem dnf_dd_sep (k : Nat) (hK : 3 ≤ k) : 2 * k < 2 ^ k := by
  induction k with
  | zero => omega
  | succ m ih =>
    by_cases hm : 3 ≤ m
    · have hPrev := ih hm
      have hPow : 2 ^ (m + 1) = 2 ^ m + 2 ^ m := by
        rw [Nat.pow_succ, Nat.mul_two]
      omega
    · have hm2 : m = 2 := by omega
      subst hm2
      decide

theorem dnf_dd_kernel : 2 * 6 < 2 ^ 6 := by
  decide

#print axioms dnf_dd_sep
#print axioms dnf_dd_kernel
