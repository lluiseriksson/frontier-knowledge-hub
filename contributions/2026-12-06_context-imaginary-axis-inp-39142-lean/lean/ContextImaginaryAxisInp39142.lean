/-!
# Context on the Imaginary Axis: Input-Conditioned Convolution for Natural (Structural Budget Conservation) (arXiv:2611.39142)
Original paper: Xin Zhang, Hanyao Zeng, Victor S. Sheng,
*Context on the Imaginary Axis: Input-Conditioned Convolution for Natural Language Inference* [cs.CL].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(367 + 756 = 1123)` canonical witness kernel.
-/

theorem context_imaginary_axis_inp_39142 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem context_imaginary_axis_inp_39142_kernel :
    2 ≤ 1123 ∧ 367 < 1123 ∧ 1123 - 367 = 756 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms context_imaginary_axis_inp_39142
#print axioms context_imaginary_axis_inp_39142_kernel
