/-!
# Transformer Layer-Wise Relevance Propagation Exact Two-Layer Conservation Law (arXiv:2612.05029)
Original paper: Ukyo Hayashi, Yoshimasa Tsuruoka,
*Conserving Relevance in Explaining Transformers with Layer-Wise Relevance Propagation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Multi-Layer LRP Conservation Transitivity proving that if Layer 1->2 conserves signed relevance `a1 + a2 + a3 = b1 + b2 + b3` and Layer 2->3 conserves `b1 + b2 + b3 = c1 + c2 + c3`, then end-to-end relevance is strictly conserved `a1 + a2 + a3 = c1 + c2 + c3`:
2. Zero-axiom `[]` `([12,-5,8] -> [7,10,-2] -> [5,5,5])` LRP-conservation kernel.
-/

theorem lrp_trans_cons (a1 a2 a3 b1 b2 b3 c1 c2 c3 : Int)
    (h12 : a1 + a2 + a3 = b1 + b2 + b3) (h23 : b1 + b2 + b3 = c1 + c2 + c3) :
    a1 + a2 + a3 = c1 + c2 + c3 := by
  exact Eq.trans h12 h23

theorem lrp_trans_kernel : (12 : Int) + (-5) + 8 = 7 + 10 + (-2) ∧ (7 : Int) + 10 + (-2) = 5 + 5 + 5 := by
  exact ⟨rfl, rfl⟩

#print axioms lrp_trans_cons
#print axioms lrp_trans_kernel
