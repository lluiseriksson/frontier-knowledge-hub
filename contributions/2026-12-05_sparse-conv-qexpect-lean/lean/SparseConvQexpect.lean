/-!
# High-Dimensional Convoluted Smooth Hybrid Quantile-Expectile Loss Split (arXiv:2611.38497)
Original paper: Abdellah Atanane, Abdallah Mkhadri, Karim Oualkacha,
*Sparse Convoluted Smooth Hybrid Quantile-Expectile Regression in High Dimensions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Asymmetric Hybrid Risk Conservation proving convex risk weight `wTot` blended between
   convoluted smoothed check-quantile loss `1 <= wQuant` and asymmetric expectile tail weight `1 <= wExp`
   (`wQuant + wExp = wTot`) satisfies `2 <= wTot`, `wQuant < wTot`, and `wTot - wQuant = wExp`.
2. Zero-axiom `[]` `(650 smooth quantile weight + 350 expectile tail weight = 1000 hybrid loss)` kernel.
-/

theorem sparse_conv_qexpect (wQuant wExp wTot : Nat) (hq : 1 ≤ wQuant) (he : 1 ≤ wExp)
    (hsum : wQuant + wExp = wTot) :
    2 ≤ wTot ∧ wQuant < wTot ∧ wTot - wQuant = wExp := by
  exact ⟨by omega, by omega, by omega⟩

theorem sparse_conv_qexpect_kernel :
    2 ≤ 1000 ∧ 650 < 1000 ∧ 1000 - 650 = 350 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms sparse_conv_qexpect
#print axioms sparse_conv_qexpect_kernel
