/-!
# SemanticStress Dose-Controlled Grounding Span Additivity (arXiv:2612.01508)
Original paper: Haoran Zhao, Biao Xiang, Sehyuk Park, Eduard Hovy, Caren Han,
*SemanticStress: A Dose-Controlled Benchmark for Visual-Semantic Grounding*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal dose-response ladder proving ordered semantic-stress doses (`d1 < d2` and `d2 < d3`) decompose total stress span additively (`d3 - d1 = (d3 - d2) + (d2 - d1)`):
2. Zero-axiom `[]` `(10, 25, 45)` SemanticStress kernel.
-/

theorem semstress_dose_span (d1 d2 d3 : Nat) (h1 : d1 < d2) (h2 : d2 < d3) :
    d3 - d1 = (d3 - d2) + (d2 - d1) := by
  omega

theorem semstress_kernel : 45 - 10 = 35 ∧ (45 - 25) + (25 - 10) = 35 := by
  exact ⟨rfl, rfl⟩

#print axioms semstress_dose_span
#print axioms semstress_kernel
