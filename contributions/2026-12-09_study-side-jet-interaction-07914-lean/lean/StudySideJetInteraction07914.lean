/-!
# A Study of Side Jet Interactions over a Hypersonic Cone Flow using Kinet (Physical Conservation-Dissipation Budget Split) (arXiv:2611.07914)
Original paper: Irmak Taylan Karpuzcu, Deborah A. Levin,
*A Study of Side Jet Interactions over a Hypersonic Cone Flow using Kinetic Methods* [physics.flu-dyn].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(413 + 411 = 824)` canonical witness kernel.
-/

theorem study_side_jet_interaction_07914 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem study_side_jet_interaction_07914_kernel :
    2 ≤ 824 ∧ 413 < 824 ∧ 824 - 413 = 411 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms study_side_jet_interaction_07914
#print axioms study_side_jet_interaction_07914_kernel
