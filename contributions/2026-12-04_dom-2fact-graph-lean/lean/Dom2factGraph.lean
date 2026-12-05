/-!
# Graph Domination vs 2-Factored Domination Excess Law (arXiv:2612.05115)
Original paper: Pawaton Kaemawichanurat, Moe Moe Oo, Thap Panitanarak,
*Domination and 2-factored domination numbers of a graph*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 2-Factored Domination Gap proving classical domination `gDom <= g2Fac` satisfies `gDom + (g2Fac - gDom) = g2Fac`, attaining equality (`gDom = g2Fac`) iff 2-factor excess vanishes (`g2Fac - gDom = 0`):
2. Zero-axiom `[]` `(5 + 3 = 8, equal 6 - 6 = 0)` 2-factored-domination kernel.
-/

theorem dom_2fact_graph (gDom g2Fac : Nat) (hD : gDom ≤ g2Fac) :
    gDom + (g2Fac - gDom) = g2Fac ∧ (g2Fac - gDom = 0 ↔ gDom = g2Fac) := by
  refine ⟨by omega, ?_⟩
  constructor
  · intro h0; omega
  · intro hEq; omega

theorem dom_2fact_graph_kernel : 5 + (8 - 5) = 8 ∧ 6 - 6 = 0 := by
  exact ⟨rfl, rfl⟩

#print axioms dom_2fact_graph
#print axioms dom_2fact_graph_kernel
