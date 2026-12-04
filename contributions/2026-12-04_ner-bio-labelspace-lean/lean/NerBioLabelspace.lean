/-!
# Named-Entity-Recognition BIO vs BIOES Label-Space Cardinality Hierarchy (arXiv:2612.02263)
Original paper: Rafael Oleques Nunes, Dennis Giovani Balreira, Joel Luís Carbonera,
*Understanding the Impact of Label Space Design in Named Entity Recognition*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal NER tagging-scheme ordering proving for every positive entity-type inventory `1 <= C`, `C < 2 * C + 1 < 4 * C + 1` with exact BIO-to-BIOES tag expansion `(4 * C + 1) - (2 * C + 1) = 2 * C`:
2. Zero-axiom `[]` `C = 8` (`8 < 17 < 33`) NER label-space kernel.
-/

theorem ner_bio_bioes_hierarchy (C : Nat) (hC : 1 ≤ C) :
    C < 2 * C + 1 ∧ 2 * C + 1 < 4 * C + 1 ∧ (4 * C + 1) - (2 * C + 1) = 2 * C := by
  exact ⟨by omega, by omega, by omega⟩

theorem ner_bio_bioes_kernel : 2 * 8 + 1 = 17 ∧ 4 * 8 + 1 = 33 := by
  exact ⟨rfl, rfl⟩

#print axioms ner_bio_bioes_hierarchy
#print axioms ner_bio_bioes_kernel
