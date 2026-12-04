/-!
# HypOC Ranking-Based Classification Linear vs Pairwise Prompting Bound (arXiv:2612.05954)
Original paper: Benoît Ronval, Pierre Dupont, Siegfried Nijssen,
*HypOC: Hypothetical Output Conditioned Prompting for Ranking-Based Classification*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Linear-vs-Pairwise Class-Ranking Savings proving for any label set of size `K >= 3`, linear per-class scoring `K` strictly beats ordered pairwise prompting `K * (K - 1)`:
2. Zero-axiom `[]` `(10 < 10 * 9 = 90)` HypOC kernel.
-/

theorem hypoc_rank_cls (K : Nat) (hK : 3 ≤ K) :
    K < K * (K - 1) := by
  have h1 : K * 1 < K * (K - 1) := Nat.mul_lt_mul_of_pos_left (by omega) (by omega)
  rw [Nat.mul_one] at h1
  exact h1

theorem hypoc_rank_cls_kernel : 10 < 10 * (10 - 1) ∧ 10 * 9 = 90 := by
  exact ⟨by decide, rfl⟩

#print axioms hypoc_rank_cls
#print axioms hypoc_rank_cls_kernel
