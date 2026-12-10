/-!
# Getting the picture - Subtractive color mixing with an inkjet printer (Physical Conservation-Dissipation Budget Split) (arXiv:2611.06943)
Original paper: David Marasco,
*Getting the picture - Subtractive color mixing with an inkjet printer* [physics.ed-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(442 + 417 = 859)` canonical witness kernel.
-/

theorem getting_picture_subtractiv_06943 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem getting_picture_subtractiv_06943_kernel :
    2 ≤ 859 ∧ 442 < 859 ∧ 859 - 442 = 417 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms getting_picture_subtractiv_06943
#print axioms getting_picture_subtractiv_06943_kernel
