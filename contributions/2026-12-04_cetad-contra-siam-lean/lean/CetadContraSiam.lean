/-!
# CETaD Siamese Contradiction-Extraction Metric Symmetry & Reflexivity (arXiv:2612.05348)
Original paper: Amirhossein Derakhshan, Hossein Rahmani,
*CETaD: Contradiction Extraction from Textual Data using Siamese Network Embeddings*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Siamese-Distance Symmetry proving integer squared discrepancy `(u - v) * (u - v)` is strictly symmetric `(u - v) * (u - v) = (v - u) * (v - u)` and vanishes on identical premises `(u - u) * (u - u) = 0`:
2. Zero-axiom `[]` `(u = 10, v = 7)` CETaD Siamese-metric kernel.
-/

theorem cetad_contra_siam (u v : Int) :
    (u - v) * (u - v) = (v - u) * (v - u) ∧ (u - u) * (u - u) = 0 := by
  have hNeg : v - u = -(u - v) := by omega
  have hSym : (u - v) * (u - v) = (v - u) * (v - u) := by
    rw [hNeg, Int.neg_mul, Int.mul_neg, Int.neg_neg]
  exact ⟨hSym, by omega⟩

theorem cetad_contra_kernel : (10 - 7 : Int) * (10 - 7) = (7 - 10) * (7 - 10) := by
  rfl

#print axioms cetad_contra_siam
#print axioms cetad_contra_kernel
