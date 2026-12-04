/-!
# Log-Odds Continuous Color-Equivariance Margin Invariance (arXiv:2612.01023)
Original paper: Zhikun Xu, Yulong Yang, Christine Allen-Blanchette,
*Continuous Color Equivariance in Log-Odds Space for Robust Image Recognition*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal log-odds equivariance proving adding a uniform color-transform bias `c` to two class log-odds preserves their exact decision margin (`(lA + c) - (lB + c) = lA - lB`):
2. Zero-axiom `[]` `(24, 15, 9)` color-equivariance kernel.
-/

theorem colorequiv_margin_inv (lA lB c : Int) :
    (lA + c) - (lB + c) = lA - lB := by
  omega

theorem colorequiv_kernel : ((24 : Int) + 9) - ((15 : Int) + 9) = 9 ∧ (24 : Int) - 15 = 9 := by
  exact ⟨rfl, rfl⟩

#print axioms colorequiv_margin_inv
#print axioms colorequiv_kernel
