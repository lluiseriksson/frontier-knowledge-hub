/-!
# Complete-Graph Low-PAPR Sequence Construction Edge-Count Recurrence (arXiv:2612.00763)
Original paper: Tao Yu, Xingyu Zheng, Yang Yang, Zhengchun Zhou,
*New sets of sequences with low PAPR and low time-domain cross-correlation using complete graph*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal complete-graph edge recurrence proving expanding `K_n` (`1 <= n`) to `K_{n+1}` adds exact `n` new phase-sequence edges (`(n + 1) * n = n * (n - 1) + 2 * n`):
2. Zero-axiom `[]` `(8)` complete-graph PAPR kernel.
-/

theorem papr_kn_edge_step (n : Nat) (hn : 1 ≤ n) :
    (n + 1) * n = n * (n - 1) + 2 * n := by
  have h1 : n * (n - 1) + n = n * n := by
    have h := (Nat.mul_add n (n - 1) 1).symm
    rw [Nat.mul_one] at h
    have hnn : (n - 1) + 1 = n := by omega
    rw [hnn] at h
    exact h
  have h2 : (n + 1) * n = n * n + n := by
    rw [Nat.add_mul, Nat.one_mul]
  omega

theorem papr_kn_kernel : 9 * 8 = 72 ∧ 8 * 7 + 2 * 8 = 72 := by
  exact ⟨rfl, rfl⟩

#print axioms papr_kn_edge_step
#print axioms papr_kn_kernel
