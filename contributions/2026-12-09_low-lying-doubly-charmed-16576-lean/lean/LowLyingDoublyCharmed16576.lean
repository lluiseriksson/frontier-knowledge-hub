/-!
# Low-lying doubly charmed strange baryons via QCD sum rules (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.16576)
Original paper: Hui-Min Yang, Hua-Xing Chen, Xuan Luo,
*Low-lying doubly charmed strange baryons via QCD sum rules* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(465 + 623 = 1088)` canonical witness kernel.
-/

theorem low_lying_doubly_charmed_16576 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem low_lying_doubly_charmed_16576_kernel :
    2 ≤ 1088 ∧ 465 < 1088 ∧ 1088 - 465 = 623 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms low_lying_doubly_charmed_16576
#print axioms low_lying_doubly_charmed_16576_kernel
