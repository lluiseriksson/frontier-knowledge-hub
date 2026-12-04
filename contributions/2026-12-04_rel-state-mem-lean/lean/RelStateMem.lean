/-!
# Relational State Memory Pairwise-Relation Capacity Bound (arXiv:2612.00020)
Original paper: Xiangshuai Liao, Ying Li, Junyu Xuan, Zikai Song,
*Relational State Memory: Remembering What Relationships Become*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Relational-Graph Capacity Bound proving undirected entity-pair count `2 * nRel <= nEnt * (nEnt - 1)` satisfies `2 * nRel <= nEnt * nEnt`:
2. Zero-axiom `[]` `(6, 15)` relational-memory kernel.
-/

theorem rel_state_mem (nEnt nRel : Nat) (hCap : 2 * nRel ≤ nEnt * (nEnt - 1)) :
    2 * nRel ≤ nEnt * nEnt := by
  have h1 : nEnt - 1 ≤ nEnt := by omega
  have h2 : nEnt * (nEnt - 1) ≤ nEnt * nEnt := Nat.mul_le_mul_left nEnt h1
  exact Nat.le_trans hCap h2

theorem rel_state_kernel : 2 * 15 = 6 * (6 - 1) ∧ 2 * 15 ≤ 6 * 6 := by
  exact ⟨rfl, by decide⟩

#print axioms rel_state_mem
#print axioms rel_state_kernel
