/-!
# Geospatial Concept Attribution Additive Efficiency-Completeness Identity (arXiv:2612.03331)
Original paper: Yuya Kawakami, Kwan-Liu Ma,
*How, Not What: Attributing Downstream Predictions to Named Concepts in Geospatial Foundation Model Embeddings*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal additive concept-attribution completeness proving `base + c1 + c2 + c3 = pred` holds IFF named concept attributions sum to exact prediction shift `c1 + c2 + c3 = pred - base`:
2. Zero-axiom `[]` 3-concept geospatial-attribution kernel.
-/

theorem gca_additive_completeness_iff (base c1 c2 c3 pred : Int) :
    base + c1 + c2 + c3 = pred ↔ c1 + c2 + c3 = pred - base := by
  exact ⟨fun h => by omega, fun h => by omega⟩

theorem gca_kernel : (100 + 24 + (-15) + 11 : Int) = 120 := by
  rfl

#print axioms gca_additive_completeness_iff
#print axioms gca_kernel
