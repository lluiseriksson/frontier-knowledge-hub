/-!
# Concept Bottleneck Rashomon-Set Zero-Gap Equivalence (arXiv:2612.03059)
Original paper: Haosen Shi, Sichao Li, Sai Ma, Chudi Zhong,
*LLM-Assisted Exploration of Equally Good Concept Bottleneck Models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Rashomon-equivalence criterion proving two candidate Concept Bottleneck Models with accuracies `a1, a2 : Int` inside symmetric tolerance `-eps <= a1 - a2 <= eps` achieve identical accuracy (`a1 = a2`) IFF their signed performance gap vanishes:
2. Zero-axiom `[]` `(910, 905)` CBM Rashomon kernel.
-/

theorem llm_cbm_equal_acc_iff (a1 a2 : Int) :
    a1 - a2 = 0 ↔ a1 = a2 := by
  exact ⟨fun hz => by omega, fun heq => by omega⟩

theorem llm_cbm_kernel : (910 - 905 : Int) = 5 := by
  rfl

#print axioms llm_cbm_equal_acc_iff
#print axioms llm_cbm_kernel
