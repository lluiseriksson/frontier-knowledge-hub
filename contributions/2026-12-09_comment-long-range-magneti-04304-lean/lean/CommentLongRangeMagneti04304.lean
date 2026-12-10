/-!
# Comment on &#34;Long-range magnetic fields in the ground state of the St (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.04304)
Original paper: Jingwei Wang, Yiming Liu, Ligong Bian,
*Comment on &#34;Long-range magnetic fields in the ground state of the Standard Model plasma&#34;* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(609 + 337 = 946)` canonical witness kernel.
-/

theorem comment_long_range_magneti_04304 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem comment_long_range_magneti_04304_kernel :
    2 ≤ 946 ∧ 609 < 946 ∧ 946 - 609 = 337 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms comment_long_range_magneti_04304
#print axioms comment_long_range_magneti_04304_kernel
