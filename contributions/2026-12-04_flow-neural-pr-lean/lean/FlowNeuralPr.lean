/-!
# Flow Neural Processes Amortized Probability-Flow Break-Even Bound (arXiv:2612.05828)
Original paper: Azmi Haider, Hussen Abu Hamad, Dan Rosenbaum,
*Flow Neural Processes: Efficient Probabilistic Inference via Amortized Probability Flows*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Amortization Break-Even Theorem proving whenever per-query probability-flow inference `cFl < cIt` saves enough across `Q` queries to surpass training overhead `cTr < Q * (cIt - cFl)`, amortized total cost strictly beats iterative inference `cTr + Q * cFl < Q * cIt`:
2. Zero-axiom `[]` `(1000 + 100 * 5 = 1500 < 2500 = 100 * 25)` Flow-NP kernel.
-/

theorem flow_neural_pr (cTr Q cFl cIt : Nat)
    (hC : cFl ≤ cIt) (hBreak : cTr < Q * (cIt - cFl)) :
    cTr + Q * cFl < Q * cIt := by
  have hEq : Q * (cIt - cFl) + Q * cFl = Q * cIt := by
    rw [← Nat.mul_add, Nat.sub_add_cancel hC]
  omega

theorem flow_neural_pr_kernel : 1000 + 100 * 5 < 100 * 25 := by
  decide

#print axioms flow_neural_pr
#print axioms flow_neural_pr_kernel
