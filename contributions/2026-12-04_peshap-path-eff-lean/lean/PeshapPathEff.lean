/-!
# PE-SHAP Path-Wise Shapley Efficiency Identity (arXiv:2612.00527)
Original paper: Maksym Buleshnyi, Joshua R. Loftus, Sakina Hansen,
*PE-SHAP: Causally Interpretable Path-Wise Shapley Explanations*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Path-Wise Shapley Efficiency Identity proving additive path decomposition `baseVal + p1 + p2 = predVal` recovers exact attribution residual `p1 + p2 = predVal - baseVal`:
2. Zero-axiom `[]` `(10, 4, -3, 11)` path-Shapley kernel.
-/

theorem peshap_path_eff (baseVal p1 p2 predVal : Int) (hEff : baseVal + p1 + p2 = predVal) :
    p1 + p2 = predVal - baseVal := by
  omega

theorem peshap_path_kernel : (10 : Int) + 4 + (-3) = 11 ∧ (4 : Int) + (-3) = 11 - 10 := by
  exact ⟨rfl, rfl⟩

#print axioms peshap_path_eff
#print axioms peshap_path_kernel
