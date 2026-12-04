/-!
# Temporal Hierarchical Diffusion Planning Horizon-Compression Dominance (arXiv:2612.00910)
Original paper: Juyan Zhang, Rhys Newbury, Tin Tran, Hanna Kurniawati, Dana Kulic, Michael Burke,
*Long-Horizon Online Planning via Temporal Hierarchical Diffusion*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal two-level hierarchical planning dominance proving planning `3 <= M` high-level subgoals plus `2 <= K` local segment steps (`M + K`) stays strictly shorter than flat horizon `M * K` (`M + K < M * K`):
2. Zero-axiom `[]` `(8, 12)` hierarchical-diffusion kernel.
-/

theorem hier_diff_horizon_dom (M K : Nat) (hM : 3 ≤ M) (hK : 2 ≤ K) :
    M + K < M * K := by
  have hm : 2 ≤ M - 1 := by omega
  have hk : 1 ≤ K - 1 := by omega
  have ha : 2 * 1 ≤ (M - 1) * (K - 1) := Nat.mul_le_mul hm hk
  have h1 : (M - 1) * (K - 1) + (M - 1) = (M - 1) * K := by
    have h := (Nat.mul_add (M - 1) (K - 1) 1).symm
    rw [Nat.mul_one] at h
    have hko : (K - 1) + 1 = K := by omega
    rw [hko] at h
    exact h
  have h2 : (M - 1) * K + K = M * K := by
    have h := (Nat.add_mul (M - 1) 1 K).symm
    rw [Nat.one_mul] at h
    have hmo : (M - 1) + 1 = M := by omega
    rw [hmo] at h
    exact h
  omega

theorem hier_diff_kernel : 8 + 12 = 20 ∧ 8 * 12 = 96 := by
  exact ⟨rfl, rfl⟩

#print axioms hier_diff_horizon_dom
#print axioms hier_diff_kernel
