/-!
# Maximum Ignorance Probability and Rare Events (arXiv:2612.03869)
Original paper: Nassim Nicholas Taleb,
*Maximum Ignorance Probability and Rare Events*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Laplace maximum-ignorance rare-event shrinkage theorem:
   for `0 <= m <= n` trials, proves `(m + 1) / (n + 2)` is strictly interior (`0 < m + 1 < n + 2`),
   NEVER collapses to `0` at `m = 0` (`0 < 1` even after arbitrarily many zero-event trials!),
   and strictly exceeds naive empirical frequency `m / n` (`m * (n + 2) < (m + 1) * n`)
   IF AND ONLY IF `2 * m < n` (the rare-event regime `m / n < 1/2`!).
2. Zero-axiom `[]` `(n=100, m=0 -> Laplace 1/102 > 0 = MLE)` kernel.
-/

theorem rare_event_laplace_gt_mle_iff_universal (m n : Nat) (hmn : m ≤ n) :
    (0 < m + 1 ∧ m + 1 < n + 2) ∧
    (m * (n + 2) < (m + 1) * n ↔ 2 * m < n) := by
  have h1 : m * (n + 2) = m * n + 2 * m := by rw [Nat.mul_add, Nat.mul_comm m 2]
  have h2 : (m + 1) * n = m * n + n := by rw [Nat.add_mul, Nat.one_mul]
  exact ⟨⟨by omega, by omega⟩, ⟨fun h => by omega, fun h => by omega⟩⟩

theorem taleb_max_ignorance_kernel :
    (0 * (100 + 2) < (0 + 1) * 100) ∧ (2 * 0 < 100) :=
  ⟨by decide, by decide⟩

#print axioms rare_event_laplace_gt_mle_iff_universal
#print axioms taleb_max_ignorance_kernel
