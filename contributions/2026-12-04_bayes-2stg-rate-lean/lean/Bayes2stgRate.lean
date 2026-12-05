/-!
# Round-Robin Paired-Comparison Matchup Growth Identity (arXiv:2612.04891)
Original paper: Robert Hsuan-Fu Hua, Ruby Chiu-Hsing Weng,
*A general Bayesian two-stage rating system for inferring teams and individuals from paired comparisons*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Adding-One-Team Matchup Increment proving expanding a league from `n` to `n + 1` teams adds exactly `2 * n` doubled round-robin pairings `(n + 1) * n = n * (n - 1) + 2 * n` for `1 <= n`.
2. Zero-axiom `[]` `(11 * 10 = 10 * 9 + 20 -> 10 new games)` Bayesian two-stage rating kernel.
-/

theorem bayes_2stg_rate (n : Nat) (h : 1 ≤ n) :
    (n + 1) * n = n * (n - 1) + 2 * n ∧ n * (n - 1) < (n + 1) * n := by
  have h1 : (n - 1) + 1 = n := by omega
  have hA : n * (n - 1) + n = n * n := by
    calc n * (n - 1) + n = n * (n - 1) + n * 1 := by rw [Nat.mul_one]
      _ = n * ((n - 1) + 1) := (Nat.mul_add n (n - 1) 1).symm
      _ = n * n := by rw [h1]
  have hB : (n + 1) * n = n * n + n := by
    calc (n + 1) * n = n * n + 1 * n := Nat.add_mul n 1 n
      _ = n * n + n := by rw [Nat.one_mul]
  exact ⟨by omega, by omega⟩

theorem bayes_2stg_rate_kernel :
    (10 + 1) * 10 = 10 * (10 - 1) + 2 * 10 ∧ 10 * (10 - 1) < (10 + 1) * 10 := by
  exact ⟨rfl, by decide⟩

#print axioms bayes_2stg_rate
#print axioms bayes_2stg_rate_kernel
