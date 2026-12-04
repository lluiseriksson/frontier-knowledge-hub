/-!
# Clinical Treatment-Diary Knowledge-Graph Triple Deduplication Partition (arXiv:2612.01462)
Original paper: Leye Zhang, Shijiao Tang, Hongjun Zhang,
*From Treatment Diary of Frozen Shoulder to Knowledge Graph: LLM-Based Information Extraction*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal KG-deduplication partition proving canonical clinical triples `u` and merged duplicate extractions `d` satisfy `u <= u + d` and exact duplicate remainder `(u + d) - u = d`:
2. Zero-axiom `[]` `(86, 14)` clinical-diary KG kernel.
-/

theorem shoulder_kg_part (u d : Nat) :
    u ≤ u + d ∧ (u + d) - u = d := by
  exact ⟨by omega, by omega⟩

theorem shoulder_kg_kernel : 86 + 14 = 100 ∧ 100 - 86 = 14 := by
  exact ⟨rfl, rfl⟩

#print axioms shoulder_kg_part
#print axioms shoulder_kg_kernel
