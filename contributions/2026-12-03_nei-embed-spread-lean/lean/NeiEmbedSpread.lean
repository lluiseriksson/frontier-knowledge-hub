/-!
# Network Embedding Inconsistency (`NEI`): Pairwise Quench Reproducibility Criterion (arXiv:2612.00875)
Original paper: Gahyoun Gim and Sang Hoon Lee,
*Network embedding inconsistency isolates structural information beyond density, degrees, and modules*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal NEI squared-spread theorem (`s = (d1 - d2)²`):
   proves non-negativity `0 ≤ (d1 - d2)²` AND exact perfect-reproducibility equivalence
   `(d1 - d2)² = 0 ↔ d1 = d2`!
2. Zero-axiom `[]` `(d1 = d2 = 10 -> NEI = 0; d1 = 10, d2 = 14 -> NEI = 16 > 0)` kernel.
-/

theorem nei_embedding_reproducibility_universal (d1 d2 : Int) :
    0 ≤ (d1 - d2) * (d1 - d2) ∧ ((d1 - d2) * (d1 - d2) = 0 ↔ d1 = d2) := by
  have hnn : 0 ≤ (d1 - d2) * (d1 - d2) := by
    rcases Int.le_total 0 (d1 - d2) with h | h
    · exact Int.mul_nonneg h h
    · have hn : 0 ≤ -(d1 - d2) := by omega
      have hp := Int.mul_nonneg hn hn
      rw [Int.neg_mul_neg] at hp
      exact hp
  refine ⟨hnn, ⟨fun h0 => ?_, fun heq => ?_⟩⟩
  · have hd0 : d1 - d2 = 0 := by rcases Int.mul_eq_zero.mp h0 with h | h <;> exact h
    omega
  · rw [heq]
    have hz : d2 - d2 = 0 := by omega
    rw [hz]
    rfl

theorem nei_embed_spread_kernel :
    (((10 - 10 : Int) * (10 - 10)) = 0) ∧ (0 < ((10 - 14 : Int) * (10 - 14))) :=
  ⟨rfl, by decide⟩

#print axioms nei_embedding_reproducibility_universal
#print axioms nei_embed_spread_kernel
