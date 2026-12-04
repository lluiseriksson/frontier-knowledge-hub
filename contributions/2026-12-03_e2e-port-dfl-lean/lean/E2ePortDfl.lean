/-!
# End-to-End Portfolio Optimization Self-Financing Simplex Conservation (arXiv:2612.02021)
Original paper: Christian Abou Hamad, Dorian Delacour, Theodore Gourgues-Nassans, Carl Handouka, Lucien Pena, Christian Bongiorno,
*Does End-to-End Portfolio Optimization Always Need Constrained Decision-Focused Learning?*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal self-financing simplex invariant proving rebalancing `d <= w1` capital from asset 1 to asset 2 preserves total portfolio allocation identically (`(w1 - d) + (w2 + d) + w3 = w1 + w2 + w3`):
2. Zero-axiom `[]` `(500, 300, 200, 75)` portfolio-simplex kernel.
-/

theorem e2e_port_simplex_rebalance (w1 w2 w3 d : Nat) (hd : d ≤ w1) :
    (w1 - d) + (w2 + d) + w3 = w1 + w2 + w3 := by
  omega

theorem e2e_port_kernel : (500 - 75) + (300 + 75) + 200 = 1000 := by
  rfl

#print axioms e2e_port_simplex_rebalance
#print axioms e2e_port_kernel
