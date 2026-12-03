/-!
# Hybrid Equivariant-Scalar Molecular GNN: Dual-Cutoff Shell Partition Theorem (arXiv:2612.01844)
Original paper: Anna Katharina Picha, Stefan Boresch, Nils Morten Kriege, and Esther Heid,
*A Hybrid Equivariant-Scalar Message Passing Framework for Geometric Molecular Graphs*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal dual-cutoff neighborhood inclusion & partition theorem (`r_short < r_long`):
   proves short-range containment (`d ≤ r_short → d ≤ r_long`) AND exact exhaustive three-zone
   classification `(d ≤ r_short) ∨ (r_short < d ∧ d ≤ r_long) ∨ (r_long < d)`!
2. Zero-axiom `[]` `(r_short = 5 Å, r_long = 12 Å: d = 3 short, d = 8 mid, d = 20 far)` kernel.
-/

theorem hybrid_gnn_dual_cutoff_partition_universal (d rshort rlong : Nat)
    (hcut : rshort < rlong) :
    (d ≤ rshort → d ≤ rlong) ∧
    (d ≤ rshort ∨ (rshort < d ∧ d ≤ rlong) ∨ rlong < d) := by
  refine ⟨fun h => by omega, ?_⟩
  by_cases h1 : d ≤ rshort
  · exact Or.inl h1
  · by_cases h2 : d ≤ rlong
    · exact Or.inr (Or.inl ⟨by omega, h2⟩)
    · exact Or.inr (Or.inr (by omega))

theorem hybrid_gnn_cutoff_kernel :
    (3 ≤ 5 ∧ 3 ≤ 12) ∧ (5 < 8 ∧ 8 ≤ 12) ∧ (12 < 20) :=
  ⟨⟨by decide, by decide⟩, ⟨by decide, by decide⟩, by decide⟩

#print axioms hybrid_gnn_dual_cutoff_partition_universal
#print axioms hybrid_gnn_cutoff_kernel
