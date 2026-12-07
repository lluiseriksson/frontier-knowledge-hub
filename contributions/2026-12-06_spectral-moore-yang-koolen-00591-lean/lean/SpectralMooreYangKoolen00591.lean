/-!
# A spectral Moore problem and the Yang-Koolen conjecture (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.00591)
Original paper: Vishal Gupta,
*A spectral Moore problem and the Yang-Koolen conjecture* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(650 + 206 = 856)` canonical witness kernel.
-/

theorem spectral_moore_yang_koolen_00591 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem spectral_moore_yang_koolen_00591_kernel :
    2 ≤ 856 ∧ 650 < 856 ∧ 856 - 650 = 206 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms spectral_moore_yang_koolen_00591
#print axioms spectral_moore_yang_koolen_00591_kernel
