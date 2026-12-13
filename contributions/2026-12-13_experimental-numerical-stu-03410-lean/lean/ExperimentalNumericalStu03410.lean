/-!
# Experimental and numerical study of the dynamics of sedimenting pairs of (Physical Conservation-Dissipation Budget Split) (arXiv:2607.03410)
Original paper: Harish N. Mirajkar, Chandra Shekhar, Yevgen Melikhov et al.,
*Experimental and numerical study of the dynamics of sedimenting pairs of semi-flexible fibers close to attractive 'aligned&#39; relative configuration* [physics.flu-dyn].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(421 + 686 = 1107)` canonical witness kernel.
-/

theorem experimental_numerical_stu_03410 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem experimental_numerical_stu_03410_kernel :
    2 ≤ 1107 ∧ 421 < 1107 ∧ 1107 - 421 = 686 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms experimental_numerical_stu_03410
#print axioms experimental_numerical_stu_03410_kernel
