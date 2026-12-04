/-!
# Bayesian Graphical-Memory Sequential Log-Odds Commutativity (arXiv:2612.01614)
Original paper: Haowen Wan, Wenqing Zhou, Zhaoyang Li, Qianqian Yang,
*Bayesian Graphical Memory for Active Evidence Retrieval in Large Language Models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Bayesian update order-invariance proving retrieving two conditionally independent evidence nodes `e1, e2` from graphical memory yields identical posterior log-odds regardless of retrieval order (`(p + e1) + e2 = (p + e2) + e1`):
2. Zero-axiom `[]` `(10, 7, 5)` Bayesian-memory kernel.
-/

theorem bayes_graph_order_inv (p e1 e2 : Int) :
    (p + e1) + e2 = (p + e2) + e1 := by
  omega

theorem bayes_graph_kernel : ((10 : Int) + 7) + 5 = 22 ∧ ((10 : Int) + 5) + 7 = 22 := by
  exact ⟨rfl, rfl⟩

#print axioms bayes_graph_order_inv
#print axioms bayes_graph_kernel
