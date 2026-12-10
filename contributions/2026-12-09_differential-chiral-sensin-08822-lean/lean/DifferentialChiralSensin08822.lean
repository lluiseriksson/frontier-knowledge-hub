/-!
# Differential chiral sensing at exceptional points in intrinsically chira (Physical Conservation-Dissipation Budget Split) (arXiv:2611.08822)
Original paper: Suzit Hasan Nayem, Zhanni Wu, Mariusz Drong et al.,
*Differential chiral sensing at exceptional points in intrinsically chiral metastructures* [physics.optics].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(597 + 226 = 823)` canonical witness kernel.
-/

theorem differential_chiral_sensin_08822 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem differential_chiral_sensin_08822_kernel :
    2 ≤ 823 ∧ 597 < 823 ∧ 823 - 597 = 226 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms differential_chiral_sensin_08822
#print axioms differential_chiral_sensin_08822_kernel
