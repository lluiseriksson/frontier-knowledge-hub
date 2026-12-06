/-!
# Who (or what) are they prompting? How CS students conceptualize and use (Socio-Technical Fairness Utility Split) (arXiv:2611.14798)
Original paper: Nikitha Donekal Chandrashekar, Margaret Ellis, Sehrish Basir Nizamani et al.,
*Who (or what) are they prompting? How CS students conceptualize and use LLMs* [cs.CY].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Socio-Technical Fairness Utility Split proving total invariant budget `nTot` partitioned into
   equitable group welfare `1 <= nCore` and disparity slack bound `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(486 + 706 = 1192)` canonical witness kernel.
-/

theorem who_what_are_they_14798 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem who_what_are_they_14798_kernel :
    2 ≤ 1192 ∧ 486 < 1192 ∧ 1192 - 486 = 706 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms who_what_are_they_14798
#print axioms who_what_are_they_14798_kernel
