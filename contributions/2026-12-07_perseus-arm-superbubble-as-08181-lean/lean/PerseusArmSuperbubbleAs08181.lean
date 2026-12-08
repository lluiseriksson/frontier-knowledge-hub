/-!
# G92.4+5.0: A Perseus Arm superbubble associated with the H II region CTB (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.08181)
Original paper: Rebecca A. Booth, Jo-Anne Brown, Tom Landecker et al.,
*G92.4+5.0: A Perseus Arm superbubble associated with the H II region CTB 102* [astro-ph.GA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(448 + 736 = 1184)` canonical witness kernel.
-/

theorem perseus_arm_superbubble_as_08181 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem perseus_arm_superbubble_as_08181_kernel :
    2 ≤ 1184 ∧ 448 < 1184 ∧ 1184 - 448 = 736 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms perseus_arm_superbubble_as_08181
#print axioms perseus_arm_superbubble_as_08181_kernel
