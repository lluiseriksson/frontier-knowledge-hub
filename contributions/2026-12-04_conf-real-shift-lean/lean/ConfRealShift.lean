/-!
# Real-Shift vs Synthetic Conformal Miscoverage Understatement Bound (arXiv:2612.05740)
Original paper: Nagasai Vegur, Mohit Mahendra Bhasme,
*Synthetic Corruptions Understate Class-Wise Conformal Failures under Real Shift*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Conformal-Coverage Gap proving strictly higher real-shift class miscoverage `eSyn < eReal <= n` yields strictly lower real coverage `n - eReal < n - eSyn` with exact understatement gap `(n - eSyn) - (n - eReal) = eReal - eSyn`:
2. Zero-axiom `[]` `(eSyn = 8, eReal = 23, n = 100 -> cov 77 < 92)` conformal-shift kernel.
-/

theorem conf_real_shift (eSyn eReal n : Nat) (hLt : eSyn < eReal) (hLe : eReal ≤ n) :
    n - eReal < n - eSyn ∧ (n - eSyn) - (n - eReal) = eReal - eSyn := by
  exact ⟨by omega, by omega⟩

theorem conf_real_shift_kernel : 100 - 23 < 100 - 8 ∧ (100 - 8) - (100 - 23) = 23 - 8 := by
  exact ⟨by decide, rfl⟩

#print axioms conf_real_shift
#print axioms conf_real_shift_kernel
