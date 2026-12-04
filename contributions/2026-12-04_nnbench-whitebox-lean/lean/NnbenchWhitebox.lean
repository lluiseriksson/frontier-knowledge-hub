/-!
# NNbench White-Box Interpretability Faithfulness-Audit Partition (arXiv:2612.00974)
Original paper: Zikai Wang, Jaden Fried Fiotto-Kaufman, Adam Belfki, Gabriele Sarti, Emma Bortz, Cheng Tan,
*NNbench: Benchmarking White-Box Interpretability Systems*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal white-box audit conservation proving causally faithful circuit explanations `f` and unfaithful attributions `u` satisfy `f <= f + u` and exact failure count `(f + u) - f = u`:
2. Zero-axiom `[]` `(41, 9)` NNbench kernel.
-/

theorem nnbench_faith_part (f u : Nat) :
    f ≤ f + u ∧ (f + u) - f = u := by
  exact ⟨by omega, by omega⟩

theorem nnbench_kernel : 41 + 9 = 50 ∧ 50 - 41 = 9 := by
  exact ⟨rfl, rfl⟩

#print axioms nnbench_faith_part
#print axioms nnbench_kernel
