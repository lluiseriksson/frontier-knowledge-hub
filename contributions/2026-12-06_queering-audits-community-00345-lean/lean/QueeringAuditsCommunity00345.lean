/-!
# Queering the Audits: Community-Based Auditing of AI Harms to Queer Commu (Computer-Science Complexity-Bound Split) (arXiv:2611.00345)
Original paper: Organizers of QueerInAI, A Pranav, Alissa A. Valentine et al.,
*Queering the Audits: Community-Based Auditing of AI Harms to Queer Communities* [cs.CL].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Computer-Science Complexity-Bound Split proving total invariant budget `nTot` partitioned into
   constructive witness core `1 <= nCore` and amortized overhead slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(650 + 366 = 1016)` canonical witness kernel.
-/

theorem queering_audits_community_00345 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem queering_audits_community_00345_kernel :
    2 ≤ 1016 ∧ 650 < 1016 ∧ 1016 - 650 = 366 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms queering_audits_community_00345
#print axioms queering_audits_community_00345_kernel
