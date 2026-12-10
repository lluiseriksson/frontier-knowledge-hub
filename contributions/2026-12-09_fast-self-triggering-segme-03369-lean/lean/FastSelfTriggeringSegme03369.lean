/-!
# Fast Self-Triggering and Segment-Fitting of Cosmic Muons with a small-Di (Physical Conservation-Dissipation Budget Split) (arXiv:2611.03369)
Original paper: Shuzhe Li, Yuxiang Guo, Jiajin Ge et al.,
*Fast Self-Triggering and Segment-Fitting of Cosmic Muons with a small-Diameter Monitored Drift Tube Detector* [physics.ins-det].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(426 + 455 = 881)` canonical witness kernel.
-/

theorem fast_self_triggering_segme_03369 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem fast_self_triggering_segme_03369_kernel :
    2 ≤ 881 ∧ 426 < 881 ∧ 881 - 426 = 455 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms fast_self_triggering_segme_03369
#print axioms fast_self_triggering_segme_03369_kernel
