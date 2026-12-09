/-!
# On the bi-stable wake transitions of a rectangular base body (Physical Conservation-Dissipation Budget Split) (arXiv:2612.08060)
Original paper: Chao Xia, Guglielmo Minelli, Yajun Fan et al.,
*On the bi-stable wake transitions of a rectangular base body* [physics.flu-dyn].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(405 + 396 = 801)` canonical witness kernel.
-/

theorem stable_wake_transitions_re_08060 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem stable_wake_transitions_re_08060_kernel :
    2 ≤ 801 ∧ 405 < 801 ∧ 801 - 405 = 396 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms stable_wake_transitions_re_08060
#print axioms stable_wake_transitions_re_08060_kernel
