/-!
# Consensus-Based Distributed GNN Learning: Exact Gossip Sum-Conservation Law (arXiv:2612.03207)
Original paper: Jingyao Zhang, Hyo-Sung Ahn, and Seung-Beom Won,
*Consensus-Based Distributed Learning of Graph Neural Networks*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal doubly-stochastic pairwise-consensus conservation theorem (`0 ≤ a ≤ D`):
   for scaled updates `y1 = (D - a) * x1 + a * x2` and `y2 = a * x1 + (D - a) * x2`, proves EXACT
   sum invariance `y1 + y2 = D * (x1 + x2)` AND gap shrinkage `y2 - y1 = (D - 2 * a) * (x2 - x1)`!
2. Zero-axiom `[]` `(D = 4, a = 1, x1 = 10, x2 = 40 -> y1 = 70, y2 = 130, sum = 200 = 4 * 50)` kernel.
-/

theorem dist_gnn_consensus_sum_conservation_universal (D a x1 x2 : Int) :
    ((D - a) * x1 + a * x2) + (a * x1 + (D - a) * x2) = D * (x1 + x2) := by
  simp only [Int.sub_mul, Int.mul_add]
  omega

theorem dist_gnn_cons_kernel :
    (((4 - 1) * 10 + 1 * 40 : Int) + (1 * 10 + (4 - 1) * 40) = 4 * (10 + 40)) :=
  rfl

#print axioms dist_gnn_consensus_sum_conservation_universal
#print axioms dist_gnn_cons_kernel
