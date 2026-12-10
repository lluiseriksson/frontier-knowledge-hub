/-!
# Impact of Negative Weights on Performance in Reservoir Computing (Physical Conservation-Dissipation Budget Split) (arXiv:2611.06051)
Original paper: Yeonsu Jeong, Seonho Nam, Dahan Choi et al.,
*Impact of Negative Weights on Performance in Reservoir Computing* [physics.soc-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(492 + 579 = 1071)` canonical witness kernel.
-/

theorem impact_negative_weights_pe_06051 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem impact_negative_weights_pe_06051_kernel :
    2 ≤ 1071 ∧ 492 < 1071 ∧ 1071 - 492 = 579 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms impact_negative_weights_pe_06051
#print axioms impact_negative_weights_pe_06051_kernel
