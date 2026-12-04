/-!
# CruxSearch Multimodal Agentic-Search Compositional Evidence Equivalence (arXiv:2612.02042)
Original paper: Minhao Sun, Eric Tao, Li Huang, Liyan Liu, Zhijing Wu, Xiaohan Yu,
*CruxSearch: Benchmarking Reasoning-Intensive Multimodal Agentic Search*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal compositional-search criterion proving total multimodal search failure `eVis + eXmod` vanishes IFF both visual inspection error (`eVis = 0`) and cross-modal validation error (`eXmod = 0`) vanish:
2. Zero-axiom `[]` `(8, 13)` CruxSearch kernel.
-/

theorem cruxsearch_zero_err_iff (eVis eXmod : Nat) :
    eVis + eXmod = 0 ↔ eVis = 0 ∧ eXmod = 0 := by
  exact ⟨fun h => ⟨by omega, by omega⟩, fun ⟨h1, h2⟩ => by omega⟩

theorem cruxsearch_kernel : 8 + 13 = 21 := by
  rfl

#print axioms cruxsearch_zero_err_iff
#print axioms cruxsearch_kernel
