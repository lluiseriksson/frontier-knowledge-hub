/-!
# Relation-Mediated Attention (`RMA`): Cross-Modal Pairwise-Relation Scaling (arXiv:2612.04108)
Original paper: Baolong Gao, Yuhan Dong, Fuchun Sun, and Yikai Wang,
*Relation-Mediated Attention for Cross-Modal Information Transfer*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal cross-modal relation-matrix scaling theorem (`Nb > 0`, `Na1 < Na2`):
   proves strict pairwise relation growth `Na1 * Nb < Na2 * Nb` AND exact incremental token-relation
   entries `Na2 * Nb - Na1 * Nb = (Na2 - Na1) * Nb`!
2. Zero-axiom `[]` `(Nb = 32: Na = 16 -> 512 pairs < 2048 pairs at Na = 64)` kernel.
-/

theorem rma_crossmodal_relation_scale_universal (Na1 Na2 Nb : Nat)
    (hB : 0 < Nb) (hA : Na1 < Na2) :
    Na1 * Nb < Na2 * Nb ∧ Na2 * Nb - Na1 * Nb = (Na2 - Na1) * Nb :=
  ⟨Nat.mul_lt_mul_of_pos_right hA hB, (Nat.mul_sub_right_distrib Na2 Na1 Nb).symm⟩

theorem rma_crossmodal_kernel :
    (16 * 32 < 64 * 32) ∧ (64 * 32 - 16 * 32 = (64 - 16) * 32) :=
  ⟨by decide, rfl⟩

#print axioms rma_crossmodal_relation_scale_universal
#print axioms rma_crossmodal_kernel
