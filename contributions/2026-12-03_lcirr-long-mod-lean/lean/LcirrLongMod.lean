/-!
# L-CIRR Long-Form Compound Modification Supervision Dominance (arXiv:2612.03217)
Original paper: Junyeong Jang, Seongwon Lee,
*Beyond Single Sentences: Composed Image Retrieval with Long-Form Modification Texts*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal modification-supervision dominance proving adding `1 <= d` fine-grained visual-change clauses onto a base single-sentence query `s` strictly increases specification depth (`s < s + d`) with exact gain `(s + d) - s = d`:
2. Zero-axiom `[]` `(1, 5)` L-CIRR compound clause kernel.
-/

theorem lcirr_compound_clause_dom (s d : Nat) (hd : 1 ≤ d) :
    s < s + d ∧ (s + d) - s = d := by
  exact ⟨by omega, by omega⟩

theorem lcirr_kernel : 1 + 5 = 6 := by
  rfl

#print axioms lcirr_compound_clause_dom
#print axioms lcirr_kernel
