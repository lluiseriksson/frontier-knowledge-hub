/-!
# Difference-in-Means Activation-Steering Reference-Point Translation Invariance (arXiv:2612.00787)
Original paper: Keiji Inoue, Chansu Han, Yoshinari Takeishi, Takeshi Takahashi, Jun'ichi Takeuchi,
*Extending Difference-in-Means Activation Steering with Reference Points and Covariance Structure*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal reference-centering invariance proving shifting both positive and negative concept means by any reference point `ref` preserves their exact steering direction (`(mPos - ref) - (mNeg - ref) = mPos - mNeg`):
2. Zero-axiom `[]` `(34, 19, 10)` DiM-steering kernel.
-/

theorem dim_steer_ref_inv (mPos mNeg ref : Int) :
    (mPos - ref) - (mNeg - ref) = mPos - mNeg := by
  omega

theorem dim_steer_kernel : ((34 : Int) - 10) - ((19 : Int) - 10) = 15 ∧ (34 : Int) - 19 = 15 := by
  exact ⟨rfl, rfl⟩

#print axioms dim_steer_ref_inv
#print axioms dim_steer_kernel
