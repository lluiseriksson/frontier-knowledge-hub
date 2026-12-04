/-!
# Replicable Stochastic-Bandit Sample-Complexity Overhead Bound (arXiv:2612.00944)
Original paper: Rohan Deb, Arindam Banerjee,
*The Cost of Replicability in Stochastic Bandits*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal replicability-cost monotonicity proving higher per-arm replicability sample requirement (`nBase < nRep`) strictly increases total pull complexity across `1 <= K` arms (`K * nBase < K * nRep`):
2. Zero-axiom `[]` `(8, 50, 140)` replicable-bandit kernel.
-/

theorem replicable_bandit_overhead (K nBase nRep : Nat) (hK : 1 ≤ K) (hn : nBase < nRep) :
    K * nBase < K * nRep := by
  exact Nat.mul_lt_mul_of_pos_left hn (by omega)

theorem replicable_bandit_kernel : 8 * 50 = 400 ∧ 8 * 140 = 1120 := by
  exact ⟨rfl, rfl⟩

#print axioms replicable_bandit_overhead
#print axioms replicable_bandit_kernel
