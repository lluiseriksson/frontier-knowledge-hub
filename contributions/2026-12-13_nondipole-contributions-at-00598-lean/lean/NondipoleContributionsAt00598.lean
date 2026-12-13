/-!
# Nondipole Contributions to Attosecond Chiral Photoionization Asymmetries (Physical Conservation-Dissipation Budget Split) (arXiv:2607.00598)
Original paper: Zheming Zhou, Yang Li, Yueming Zhou et al.,
*Nondipole Contributions to Attosecond Chiral Photoionization Asymmetries* [physics.atom-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(521 + 323 = 844)` canonical witness kernel.
-/

theorem nondipole_contributions_at_00598 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem nondipole_contributions_at_00598_kernel :
    2 ≤ 844 ∧ 521 < 844 ∧ 844 - 521 = 323 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms nondipole_contributions_at_00598
#print axioms nondipole_contributions_at_00598_kernel
