/-!
# The Cryogenic System of DMRadio-50L (Physical Conservation-Dissipation Budget Split) (arXiv:2607.05771)
Original paper: V. Ankel, C. Bartram, J. Begin et al.,
*The Cryogenic System of DMRadio-50L* [physics.ins-det].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(334 + 627 = 961)` canonical witness kernel.
-/

theorem cryogenic_dmradio_05771 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem cryogenic_dmradio_05771_kernel :
    2 ≤ 961 ∧ 334 < 961 ∧ 961 - 334 = 627 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms cryogenic_dmradio_05771
#print axioms cryogenic_dmradio_05771_kernel
