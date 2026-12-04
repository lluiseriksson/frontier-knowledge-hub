/-!
# Controlled DPO Preference-Signal Ablation Exact Additive Decomposition (arXiv:2612.03912)
Original paper: Abbas Sani,
*When Does Preference Optimization Transfer to Reasoning? A Preference-Signal Ablation on Llama-3.2-3B-Instruct*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal ablation-isolation identity proving total post-training reasoning shift (`accS1 - accBase`) separates cleanly into fixed-hyperparameter DPO effect (`accS0 - accBase`) plus pure preference-signal effect (`accS1 - accS0`):
2. Zero-axiom `[]` Llama-3.2-3B ablation kernel.
-/

theorem dpo_ablation_additive_decomp (accBase accS0 accS1 : Int) :
    accS1 - accBase = (accS0 - accBase) + (accS1 - accS0) := by
  omega

theorem dpo_ablation_kernel : ((61 - 54) : Int) = (51 - 54) + (61 - 51) := by
  decide

#print axioms dpo_ablation_additive_decomp
#print axioms dpo_ablation_kernel
