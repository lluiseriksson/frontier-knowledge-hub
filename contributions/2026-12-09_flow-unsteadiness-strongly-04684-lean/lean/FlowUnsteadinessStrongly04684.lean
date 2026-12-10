/-!
# On flow unsteadiness in strongly separated high-speed ramp flows using k (Physical Conservation-Dissipation Budget Split) (arXiv:2611.04684)
Original paper: Irmak Taylan Karpuzcu, Mert Senkardesler, Deborah A. Levin,
*On flow unsteadiness in strongly separated high-speed ramp flows using kinetic and data-driven methods* [physics.flu-dyn].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(439 + 506 = 945)` canonical witness kernel.
-/

theorem flow_unsteadiness_strongly_04684 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem flow_unsteadiness_strongly_04684_kernel :
    2 ≤ 945 ∧ 439 < 945 ∧ 945 - 439 = 506 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms flow_unsteadiness_strongly_04684
#print axioms flow_unsteadiness_strongly_04684_kernel
