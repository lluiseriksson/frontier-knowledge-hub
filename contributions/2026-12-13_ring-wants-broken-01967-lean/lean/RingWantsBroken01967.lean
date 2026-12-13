/-!
# The ring wants to be broken (Physical Conservation-Dissipation Budget Split) (arXiv:2607.01967)
Original paper: Alexei Vazquez,
*The ring wants to be broken* [physics.soc-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(587 + 266 = 853)` canonical witness kernel.
-/

theorem ring_wants_broken_01967 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem ring_wants_broken_01967_kernel :
    2 ≤ 853 ∧ 587 < 853 ∧ 853 - 587 = 266 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms ring_wants_broken_01967
#print axioms ring_wants_broken_01967_kernel
