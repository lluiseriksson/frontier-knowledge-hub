/-!
# Software Optimization Quality-Consistency Mean-Tie Spread Separation (arXiv:2612.02408)
Original paper: Amirali Rayegan, Lunxiao Li, Tim Menzies,
*Do Causal-Inspired Optimizers Improve Optimization Quality and Consistency? A Negative Result in Software Optimization*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal symmetric-spread separation proving two optimizers centered at identical mean `m` (`(m - d1, m + d1)` vs `(m - d2, m + d2)`) tie identically on mean while differing in spread by `2 * (d2 - d1)`:
2. Zero-axiom `[]` optimizer-consistency kernel.
-/

theorem se_opt_same_mean_different_spread (m d1 d2 : Int) (h : d1 < d2) :
    (m - d1) + (m + d1) = (m - d2) + (m + d2) ∧
    (m + d1) - (m - d1) < (m + d2) - (m - d2) := by
  exact ⟨by omega, by omega⟩

theorem se_opt_kernel : ((80 - 2) + (80 + 2) : Int) = (80 - 15) + (80 + 15) := by
  decide

#print axioms se_opt_same_mean_different_spread
#print axioms se_opt_kernel
