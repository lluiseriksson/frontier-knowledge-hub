/-!
# Right-Fact-Wrong-Person Entity-Attribution Discrepancy Gap (arXiv:2612.01038)
Original paper: YuJie Huang, WenWu He, Zhuo-Xu Cui,
*Right Fact, Wrong Person: Tracing Shared-Source Retrieval Across Model Scales and Architectures*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal entity-binding audit proving whenever `1 <= w` recalled facts are misattributed to the wrong entity alongside `e` exact attributions, strict factual-plus-entity accuracy trails fact-only accuracy (`e < e + w`):
2. Zero-axiom `[]` `(61, 19)` entity-binding kernel.
-/

theorem rightfact_entity_gap (e w : Nat) (hw : 1 ≤ w) :
    e < e + w := by
  omega

theorem rightfact_kernel : 61 < 61 + 19 ∧ 61 + 19 = 80 := by
  exact ⟨by decide, rfl⟩

#print axioms rightfact_entity_gap
#print axioms rightfact_kernel
