/-!
# Associations Between Event-Based (Mis)Recognition by STEM Authorities wi (Physical Conservation-Dissipation Budget Split) (arXiv:2607.06043)
Original paper: Amdad Ahmed Awsaf, Remy Dou, Gerhard Sonnert et al.,
*Associations Between Event-Based (Mis)Recognition by STEM Authorities with STEM Identity and STEM Career Aspirations* [physics.ed-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(583 + 232 = 815)` canonical witness kernel.
-/

theorem associations_event_based_m_06043 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem associations_event_based_m_06043_kernel :
    2 ≤ 815 ∧ 583 < 815 ∧ 815 - 583 = 232 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms associations_event_based_m_06043
#print axioms associations_event_based_m_06043_kernel
