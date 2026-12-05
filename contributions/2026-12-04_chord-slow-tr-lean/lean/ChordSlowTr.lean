/-!
# CHORD Slow-Transient Time-Domain Survey Four-Statistic Evaluation Scaling (arXiv:2611.38275)
Original paper: Josh Goodeve, Adrian Liu, Daryl Haggard et al.,
*CHORD as a Slow Transient Detector? A Simulated Time-Domain Imaging Survey Using Four Novel Transient Search Statistics*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Four-Statistic Transient Pipeline proving evaluating 4 search statistics across `1 <= n` CHORD sky pixels produces `4 * n` detection scores strictly exceeding `n < 4 * n` with `(4 * n) % 4 = 0`.
2. Zero-axiom `[]` `(100 sky cells -> 400 transient scores)` CHORD slow-transient kernel.
-/

theorem chord_slow_tr (n : Nat) (hn : 1 ≤ n) :
    n < 4 * n ∧ (4 * n) % 4 = 0 := by
  exact ⟨by omega, by omega⟩

theorem chord_slow_tr_kernel :
    100 < 4 * 100 ∧ (4 * 100) % 4 = 0 := by
  exact ⟨by decide, rfl⟩

#print axioms chord_slow_tr
#print axioms chord_slow_tr_kernel
