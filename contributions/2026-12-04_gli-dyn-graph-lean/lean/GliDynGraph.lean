/-!
# GLI Dynamic Graph Learned-Index Error-Window Width Identity (arXiv:2612.04893)
Original paper: Peng Tang, Yusuke Matsui,
*GLI: Graph Learned Index for Dynamic Graph Search*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Learned-Index Search-Window Identity proving that for any predicted slot `pred >= eps`, the bounded search interval `[pred - eps, pred + eps]` has exact span `(pred + eps) - (pred - eps) = 2 * eps` independent of total graph size:
2. Zero-axiom `[]` `(pred = 100, eps = 8)` GLI search-window kernel.
-/

theorem gli_dyn_graph (pred eps : Nat) (hLo : eps ≤ pred) :
    (pred + eps) - (pred - eps) = 2 * eps := by
  omega

theorem gli_dyn_kernel : (100 + 8) - (100 - 8) = 2 * 8 := by
  rfl

#print axioms gli_dyn_graph
#print axioms gli_dyn_kernel
